from abc import ABC, abstractmethod
from typing import Dict, Any, Optional

from services.pal.models import (
    ProviderCapability,
    NormalizedOrderRequest,
    NormalizedOrderResponse,
    NormalizedStatusResponse
)
from services.pal.exceptions import StandardizedProviderError

class ProviderInterface(ABC):
    """
    The universal Enterprise Provider Abstraction Layer (PAL) Interface.
    Every external SMM provider MUST implement this interface to be registered in the PAL Registry.
    """

    @abstractmethod
    def get_capabilities(self) -> ProviderCapability:
        """Return the metadata and capabilities of this provider."""
        pass

    @abstractmethod
    def submit_order(self, request: NormalizedOrderRequest) -> NormalizedOrderResponse:
        """Submit an order to the provider."""
        pass

    @abstractmethod
    def get_order_status(self, provider_order_id: str) -> NormalizedStatusResponse:
        """Check the status of an existing order."""
        pass

    @abstractmethod
    def cancel_order(self, provider_order_id: str) -> bool:
        """Attempt to cancel an order on the provider. Returns True if successful."""
        pass

    @abstractmethod
    def get_balance(self) -> float:
        """Retrieve the current available balance for this provider's vendor account."""
        pass

    @abstractmethod
    def health_check(self) -> bool:
        """Return True if the provider API is reachable and healthy."""
        pass

    @abstractmethod
    def retry_failed_request(self, original_request: NormalizedOrderRequest, failed_audit_id: str) -> NormalizedOrderResponse:
        """Retry a previously failed request using its audit trace."""
        pass

    @abstractmethod
    def normalize_response(self, raw_response: Dict[str, Any]) -> NormalizedOrderResponse:
        """Convert a raw provider response into the standard NormalizedOrderResponse."""
        pass

    @abstractmethod
    def normalize_error(self, raw_error: Dict[str, Any]) -> StandardizedProviderError:
        """Convert a raw provider error into a standard StandardizedProviderError."""
        pass

    @abstractmethod
    def normalize_webhook(self, raw_payload: Dict[str, Any]) -> Any:
        """Convert a raw webhook payload into the standard EnterpriseEvent.
        Return type is Any to avoid circular dependency, but should be EnterpriseEvent.
        """
        pass
