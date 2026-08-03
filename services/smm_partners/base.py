"""Core abstractions for NaijaBoost AI SMM partner integrations.

This module defines the foundational BasePALClient that all SMM partners 
inherit from. It implements the Enterprise PAL ProviderInterface, ensuring
unified behavior, normalized responses, normalized errors, and circuit breaking.
"""

from __future__ import annotations

import json
import logging
import random
import time
import uuid
from abc import abstractmethod
from collections.abc import Mapping, MutableMapping
from dataclasses import dataclass
from typing import Any, Dict, Optional, cast

import requests
from requests import Response, Session

from services.pal.interface import ProviderInterface
from services.pal.models import (
    ProviderCapability,
    NormalizedOrderRequest,
    NormalizedOrderResponse,
    NormalizedStatusResponse,
)
from services.pal.exceptions import (
    StandardizedProviderError,
    ProviderAuthenticationError,
    ProviderInsufficientFundsError,
    ProviderValidationError,
    ProviderNetworkError,
    ProviderRateLimitError,
)

logger = logging.getLogger(__name__)

@dataclass
class _CircuitState:
    state: str = "closed"  # closed | open | half-open
    failure_count: int = 0
    opened_at: Optional[float] = None


class BasePALClient(ProviderInterface):
    """Abstract base class for all SMM partner API clients integrating with PAL."""

    def __init__(self, *, provider_name: Optional[str] = None, base_url: str, api_key: str, session: Optional[Session] = None) -> None:
        self.provider_name = provider_name or self.__class__.__name__.replace("Client", "").lower()
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.session = session or self._build_session()
        self._health_check_in_progress = False
        self._circuit_state = _CircuitState()
        self._circuit_breaker_threshold = 3
        self._circuit_breaker_reset_timeout = 30.0  # seconds
        self._max_retries = 3
        self._base_backoff = 0.5
        self._max_backoff = 5.0

    # ------------------------------------------------------------------
    # Authentication helpers
    # ------------------------------------------------------------------
    @classmethod
    def build_auth_headers(cls, api_key: str) -> Dict[str, str]:
        """Return the default authentication headers for partner requests."""
        return {"Authorization": f"Bearer {api_key}"}

    def _apply_authentication(self, headers: Optional[MutableMapping[str, str]] = None) -> MutableMapping[str, str]:
        merged_headers: MutableMapping[str, str] = {
            "Accept": "application/json",
            **self.build_auth_headers(self.api_key),
        }
        if headers:
            merged_headers.update(headers)
        return merged_headers

    @staticmethod
    def _build_session() -> Session:
        session = requests.Session()
        session.headers.update({"Content-Type": "application/json"})
        return session

    # ------------------------------------------------------------------
    # PAL Interface Implementation
    # ------------------------------------------------------------------
    def get_capabilities(self) -> ProviderCapability:
        """Returns standard metadata capabilities for the provider."""
        return ProviderCapability(
            provider_name=self.provider_name,
            supported_services=["*"],
            supported_operations=["submit", "status", "balance", "services"],
            maximum_order_size=100000,
            minimum_order_size=10,
            rate_limits_per_minute=60,
            supports_webhooks=False,
            supports_batch=False,
            estimated_processing_time_ms=5000,
            maintenance_status=False
        )

    def submit_order(self, request: NormalizedOrderRequest) -> NormalizedOrderResponse:
        """Implements the PAL interface to submit an order."""
        if not request.service_id or request.quantity <= 0:
            raise ProviderValidationError(f"Invalid inputs for {self.provider_name}", self.provider_name)
            
        logger.info(
            f"Submitting order to {self.provider_name}",
            extra={"service_id": request.service_id, "quantity": request.quantity, "idempotency_key": request.idempotency_key}
        )
        
        headers: Dict[str, str] = {"Idempotency-Key": request.idempotency_key}
        if "headers" in request.additional_params:
            headers.update(request.additional_params.pop("headers"))
            
        raw_response = self.create_order(
            service_id=request.service_id,
            quantity=request.quantity,
            link=request.target_url,
            headers=headers,
            **request.additional_params
        )
        return self.normalize_response(raw_response)

    @abstractmethod
    def create_order(self, *, service_id: str, quantity: int, **kwargs: Any) -> Mapping[str, Any]:
        """Vendor-specific implementation to create an order."""

    def get_order_status(self, provider_order_id: str) -> NormalizedStatusResponse:
        """Implements the PAL interface to get order status."""
        raw = self.check_status(provider_order_id)
        
        status = str(raw.get("status", "unknown")).lower()
        remains = int(raw.get("remains", 0))
        start_count = int(raw.get("start_count", 0))
        
        return NormalizedStatusResponse(
            provider_order_id=provider_order_id,
            status=status,
            remains=remains,
            start_count=start_count,
            raw_response=dict(raw)
        )

    @abstractmethod
    def check_status(self, order_id: str) -> Mapping[str, Any]:
        """Vendor-specific implementation to check order status."""

    def cancel_order(self, provider_order_id: str) -> bool:
        """Default fallback since most PerfectPanel clones don't natively support cancelling via API."""
        return False

    def health_check(self) -> bool:
        """Checks if the provider is healthy by reading balance."""
        if self._health_check_in_progress:
            return True
        self._health_check_in_progress = True
        try:
            self.get_balance()
            return True
        except StandardizedProviderError:
            return False
        finally:
            self._health_check_in_progress = False

    @abstractmethod
    def get_balance(self) -> float:
        """Vendor-specific implementation to read balance. Must return a float."""
        
    def retry_failed_request(self, original_request: NormalizedOrderRequest, failed_audit_id: str) -> NormalizedOrderResponse:
        """Idempotent retry handler."""
        return self.submit_order(original_request)

    def normalize_response(self, raw_response: Dict[str, Any]) -> NormalizedOrderResponse:
        provider_order_id = str(raw_response.get("order", raw_response.get("id", "")))
        return NormalizedOrderResponse(
            provider_order_id=provider_order_id,
            status="accepted" if provider_order_id else "unknown",
            cost_deducted=float(raw_response.get("charge", raw_response.get("price", 0.0))),
            raw_response=raw_response
        )

    def normalize_error(self, raw_error: Dict[str, Any]) -> StandardizedProviderError:
        """Translate vendor-specific errors into standard PAL exceptions."""
        status = str(raw_error.get("status", "")).lower()
        error_code = str(raw_error.get("error_code", raw_error.get("code", ""))).lower()
        message = str(raw_error.get("error", raw_error.get("message", "")))

        diagnostic = message or status or error_code or "Unknown partner error"
        lower_msg = diagnostic.lower()
        
        if "insufficient" in lower_msg or "not enough funds" in lower_msg or error_code == "insufficient_funds":
            return ProviderInsufficientFundsError("Insufficient funds", self.provider_name, raw_error)
            
        if "reject" in lower_msg or error_code in {"order_rejected", "order_failed"}:
            return ProviderValidationError("Order rejected", self.provider_name, raw_error)
            
        if "invalid service" in lower_msg or "service not found" in lower_msg or error_code in {"invalid_service", "service_not_found"}:
            return ProviderValidationError("Invalid service", self.provider_name, raw_error)

        if "auth" in lower_msg or "invalid key" in lower_msg or error_code == "incorrect_key":
            return ProviderAuthenticationError("Authentication failed", self.provider_name, raw_error)
            
        return StandardizedProviderError("Provider error", self.provider_name, raw_error)

    def normalize_webhook(self, raw_payload: Dict[str, Any]) -> Any:
        """
        Base implementation for JAP/PerfectPanel webhooks.
        Translates raw webhook payload to EnterpriseEvent.
        """
        from services.eeg.models import EnterpriseEvent
        from services.eeg.security import EEGSecurityInterceptor
        
        status = str(raw_payload.get('status', 'unknown')).lower()
        provider_event_id = str(raw_payload.get('id', ''))
        
        # Determine event type
        event_type = f"order_{status}"
        if status == 'partial':
            event_type = 'partial_completion'
            
        # Determine idempotency key
        idempotency_key = EEGSecurityInterceptor.generate_idempotency_key(
            self.provider_name, provider_event_id, raw_payload
        )
        
        return EnterpriseEvent(
            event_id=idempotency_key,
            provider=self.provider_name,
            event_type=event_type,
            provider_event_id=provider_event_id,
            order_id=str(raw_payload.get('order', '')),
            status=status,
            payload=raw_payload,
            normalized_data={
                "remains": int(raw_payload.get("remains", 0)),
                "charge": float(raw_payload.get("charge", 0.0)),
                "start_count": int(raw_payload.get("start_count", 0)),
            },
            idempotency_key=idempotency_key
        )

    # ------------------------------------------------------------------
    # Shared request helper (Handles retries, circuit breaker, logging)
    # ------------------------------------------------------------------
    def _request(
        self,
        method: str,
        endpoint: str,
        *,
        params: Optional[Mapping[str, Any]] = None,
        json_payload: Optional[Mapping[str, Any]] = None,
        data_payload: Optional[Mapping[str, Any]] = None,
        headers: Optional[MutableMapping[str, str]] = None,
        timeout: float = 30.0,
        circuit_check: bool = True,
    ) -> Any:
        attempt = 0
        url = f"{self.base_url}/{endpoint.lstrip('/')}".rstrip("/") if endpoint else self.base_url

        if json_payload is not None and data_payload is not None:
            raise ProviderValidationError("Provide either json_payload or data_payload, not both.", self.provider_name)

        while True:
            if circuit_check and not self._health_check_in_progress:
                self._ensure_circuit_allows_request()

            request_headers = self._apply_authentication(headers)
            if data_payload is not None:
                request_headers["Content-Type"] = "application/x-www-form-urlencoded"
            elif json_payload is not None:
                request_headers["Content-Type"] = "application/json"

            try:
                response = self.session.request(
                    method=method.upper(),
                    url=url,
                    params=params,
                    json=json_payload,
                    data=data_payload,
                    headers=request_headers,
                    timeout=timeout,
                )
            except requests.RequestException as exc:
                logger.exception("Transport layer error")
                if isinstance(exc, requests.ConnectionError):
                    self._open_circuit()
                    raise ProviderNetworkError("Connection error; circuit opened", self.provider_name, {"error": str(exc)}) from exc
                self._record_failure()
                if attempt < self._max_retries:
                    attempt += 1
                    self._sleep_with_backoff(attempt)
                    continue
                raise ProviderNetworkError("Transport error", self.provider_name, {"error": str(exc)}) from exc

            if response.status_code == 429:
                self._record_failure()
                if attempt < self._max_retries:
                    attempt += 1
                    self._sleep_with_backoff(attempt)
                    continue
                raise ProviderRateLimitError("Rate limit exceeded", self.provider_name)

            if response.status_code in {502, 503}:
                self._open_circuit()
                raise ProviderNetworkError("Catastrophic provider error", self.provider_name, {"status": response.status_code, "text": response.text[:200]})

            if response.status_code in {500, 504}:
                self._record_failure()
                if attempt < self._max_retries:
                    attempt += 1
                    self._sleep_with_backoff(attempt)
                    continue
                raise ProviderNetworkError("Repeated 5xx responses", self.provider_name, {"status": response.status_code})

            payload = self._parse_response(response)
            
            if 400 <= response.status_code < 500:
                self._record_failure()
                raise self.normalize_error(payload)

            # Some providers return 200 OK but with error payload
            if isinstance(payload, dict) and ("error" in payload or payload.get("status") in {"error", "fail"}):
                self._record_failure()
                raise self.normalize_error(payload)

            self._record_success()
            return payload

    def _parse_response(self, response: Response) -> Any:
        try:
            return response.json()
        except ValueError:
            return {"text": response.text}

    # ------------------------------------------------------------------
    # Resilience helpers
    # ------------------------------------------------------------------
    def _ensure_circuit_allows_request(self) -> None:
        if self._circuit_state.state == "closed":
            return

        if self._circuit_state.state == "open":
            if self._circuit_state.opened_at is None:
                raise ProviderNetworkError("Circuit breaker open", self.provider_name)
            elapsed = time.time() - self._circuit_state.opened_at
            if elapsed < self._circuit_breaker_reset_timeout:
                raise ProviderNetworkError("Circuit breaker open; partner unstable", self.provider_name)

            self._circuit_state.state = "half-open"
            if not self.health_check():
                self._open_circuit()
                raise ProviderNetworkError("Partner health check failed; circuit remains open", self.provider_name)
            else:
                self._close_circuit()
        elif self._circuit_state.state == "half-open":
            return

    def _record_failure(self) -> None:
        if self._circuit_state.state == "half-open":
            self._open_circuit()
            return
        self._circuit_state.failure_count += 1
        if self._circuit_state.failure_count >= self._circuit_breaker_threshold:
            self._open_circuit()

    def _record_success(self) -> None:
        self._circuit_state.failure_count = 0
        if self._circuit_state.state in {"open", "half-open"}:
            self._close_circuit()

    def _open_circuit(self) -> None:
        self._circuit_state.state = "open"
        self._circuit_state.opened_at = time.time()
        self._circuit_state.failure_count = 0

    def _close_circuit(self) -> None:
        self._circuit_state.state = "closed"
        self._circuit_state.opened_at = None
        self._circuit_state.failure_count = 0

    def _sleep_with_backoff(self, attempt: int) -> None:
        capped = min(self._base_backoff * (2 ** (attempt - 1)), self._max_backoff)
        jitter = random.uniform(0, capped / 2)
        time.sleep(min(capped + jitter, self._max_backoff))

# Legacy Aliases for Backward Compatibility with ProviderOrchestrator
BaseSMMClient = BasePALClient
SMMServiceError = StandardizedProviderError
InsufficientFundsError = ProviderInsufficientFundsError
OrderRejectedError = ProviderValidationError
InvalidServiceError = ProviderValidationError
ServiceUnavailableError = ProviderNetworkError
