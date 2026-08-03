import logging
import json
from typing import Dict, Any, Optional

from sqlalchemy.orm import Session
from .models import EnterpriseEvent
from .security import EEGSecurityInterceptor
from .audit import EEGAuditLogger
from .bus import EnterpriseEventBus

from services.pal.registry import ProviderRegistry

logger = logging.getLogger(__name__)

class EnterpriseEventGateway:
    """
    The Single Secure Entry Point for all Provider Webhooks.
    """
    
    @staticmethod
    def process_webhook(
        db: Session,
        provider_name: str,
        payload: Dict[str, Any],
        signature: Optional[str] = None,
        timestamp: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Main pipeline for processing incoming webhooks.
        Returns a standard dict response to be sent back to the provider (e.g. 200 OK).
        """
        logger.info(f"[EEG] Incoming Webhook from {provider_name}")
        
        # 1. Provider Detection (from PAL Registry)
        provider_client = ProviderRegistry.get_provider(provider_name)
        if not provider_client:
            EEGAuditLogger.record_audit(db, provider_name, "unknown", "failed", failure_reason="Provider not found in PAL Registry", raw_payload=payload)
            logger.warning(f"[EEG] Rejected webhook from unknown provider: {provider_name}")
            return {"status": "error", "message": "Unknown Provider"}
            
        # 2. Timestamp Validation & Replay Protection
        if not EEGSecurityInterceptor.validate_timestamp(timestamp):
            EEGAuditLogger.record_audit(db, provider_name, "unknown", "failed", failure_reason="Replay Attack Detected: Invalid Timestamp", raw_payload=payload)
            return {"status": "error", "message": "Timestamp Drift Detected"}
            
        # 3. Signature Verification (if provider supports it)
        # Assuming secret is stored in env/settings and accessible via provider client config.
        # This will be fully implemented when providers supply their webhook secrets.
        # if signature and not EEGSecurityInterceptor.verify_signature(provider_client.webhook_secret, json.dumps(payload), signature):
        #     EEGAuditLogger.record_audit(db, provider_name, "unknown", "failed", failure_reason="Invalid HMAC Signature")
        #     return {"status": "error", "message": "Invalid Signature"}
            
        try:
            # 4. Normalize Payload using PAL
            # The provider client itself translates its raw payload into an EnterpriseEvent
            event: EnterpriseEvent = provider_client.normalize_webhook(payload)
            
            # 5. Duplicate Detection via Idempotency Key (Database Check)
            # We use WebhookAudit to ensure we haven't processed this exact state change.
            from models import WebhookAudit
            existing = db.query(WebhookAudit).filter(WebhookAudit.id == event.idempotency_key).first()
            if existing:
                logger.info(f"[EEG] Duplicate Webhook Detected: {event.idempotency_key}. Ignoring.")
                # We log the attempt but do not process. Return 200 so provider stops retrying.
                EEGAuditLogger.record_audit(db, provider_name, event.event_type, "duplicate", event.provider_event_id, event.order_id, failure_reason="Duplicate idempotency key", raw_payload=payload)
                return {"status": "success", "message": "Duplicate Ignored"}
                
            # 6. Publish to Enterprise Event Bus
            published = EnterpriseEventBus.publish(event)
            if not published:
                raise Exception("Failed to publish to Enterprise Event Bus")
                
            # 7. Secure Audit Logging (Success)
            # We manually set the WebhookAudit ID to match the idempotency key for O(1) duplicate detection
            audit_id = event.idempotency_key
            safe_payload = EEGAuditLogger.mask_secrets(payload)
            audit_record = WebhookAudit(
                id=audit_id,
                provider_name=provider_name,
                event_type=event.event_type,
                provider_order_id=event.provider_event_id,
                internal_order_id=event.order_id,
                processing_result="success",
                raw_payload=safe_payload
            )
            db.add(audit_record)
            db.commit()
            
            return {"status": "success"}
            
        except NotImplementedError:
            EEGAuditLogger.record_audit(db, provider_name, "unknown", "failed", failure_reason="Provider does not support Webhooks via PAL", raw_payload=payload)
            return {"status": "error", "message": "Webhooks Not Supported"}
        except Exception as e:
            db.rollback()
            logger.exception(f"[EEG] Fatal Error processing webhook from {provider_name}")
            EEGAuditLogger.record_audit(db, provider_name, "unknown", "failed", failure_reason=str(e), raw_payload=payload)
            return {"status": "error", "message": "Internal Server Error"}
