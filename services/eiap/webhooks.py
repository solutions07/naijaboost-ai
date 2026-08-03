import hmac
import hashlib
import uuid
from sqlalchemy.orm import Session
from models import WebhookAuditLog

class WebhookManagement:
    """
    EIAP Module 4: Webhook Management
    Secure inbound/outbound webhook proxy outside the core Provider Abstraction Layer (PAL).
    """
    
    @staticmethod
    def verify_hmac(secret: str, payload: bytes, signature: str) -> bool:
        """Verifies inbound webhook integrity."""
        expected_sig = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
        return hmac.compare_digest(expected_sig, signature)
        
    @staticmethod
    def process_inbound(db: Session, endpoint: str, payload: dict, signature: str, secret: str) -> bool:
        """
        Receives external webhook, verifies it, logs to Audit Log, and if valid, 
        publishes an event to the Enterprise Message Bus.
        """
        # Note: Payload should be bytes in real impl to verify HMAC correctly. Stubbed for architecture.
        payload_bytes = str(payload).encode('utf-8') 
        is_verified = WebhookManagement.verify_hmac(secret, payload_bytes, signature)
        
        audit_id = f"WH-{uuid.uuid4().hex[:10].upper()}"
        log = WebhookAuditLog(
            id=audit_id,
            direction="INBOUND",
            endpoint=endpoint,
            payload=payload,
            response_status=200 if is_verified else 401,
            hmac_verified=is_verified
        )
        
        try:
            db.add(log)
            db.commit()
        except Exception:
            db.rollback()
            raise
            
        if is_verified:
            # Publish to Message Bus (stub)
            pass
            
        return is_verified
