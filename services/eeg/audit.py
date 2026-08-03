import logging
import uuid
from typing import Dict, Any, Optional
from datetime import datetime

from sqlalchemy.orm import Session
from models import WebhookAudit

logger = logging.getLogger(__name__)

class EEGAuditLogger:
    """Immutable Audit Logger for Enterprise Event Gateway"""

    @staticmethod
    def mask_secrets(payload: Dict[str, Any]) -> Dict[str, Any]:
        """Ensures API keys, tokens, and secrets are masked before logging."""
        masked = payload.copy()
        sensitive_keys = ['api_key', 'token', 'secret', 'password', 'signature']
        for k in masked.keys():
            if any(s in k.lower() for s in sensitive_keys):
                masked[k] = "***MASKED***"
        return masked

    @staticmethod
    def record_audit(
        db: Session,
        provider_name: str,
        event_type: str,
        processing_result: str, # 'success', 'duplicate', 'failed'
        provider_order_id: Optional[str] = None,
        internal_order_id: Optional[str] = None,
        failure_reason: Optional[str] = None,
        raw_payload: Optional[Dict[str, Any]] = None
    ) -> str:
        """Creates an immutable WebhookAudit record in the database."""
        audit_id = f"WHA-{uuid.uuid4().hex[:12].upper()}"
        safe_payload = EEGAuditLogger.mask_secrets(raw_payload) if raw_payload else {}
        
        audit_record = WebhookAudit(
            id=audit_id,
            provider_name=provider_name,
            event_type=event_type,
            provider_order_id=provider_order_id,
            internal_order_id=internal_order_id,
            processing_result=processing_result,
            failure_reason=failure_reason[:499] if failure_reason else None,
            raw_payload=safe_payload,
            created_at=datetime.utcnow()
        )
        
        try:
            db.add(audit_record)
            db.commit()
            return audit_id
        except Exception as e:
            db.rollback()
            logger.error(f"FATAL: Failed to write WebhookAudit {audit_id}: {e}")
            return "WHA-FAILED"
