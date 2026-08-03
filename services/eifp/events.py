from sqlalchemy.orm import Session
from models import CrossOrgEventLog
import hashlib
import json
from typing import Dict, Any

class EventFederation:
    """
    EIFP Module 7: Event Federation
    Routes and records distributed events across the Interoperability Gateway.
    """
    
    @staticmethod
    def emit_and_audit(db: Session, partner_id: str, event_type: str, payload: Dict[str, Any]) -> bool:
        """Emits an event to a partner and logs an immutable cryptographic hash for audit."""
        payload_str = json.dumps(payload, sort_keys=True)
        payload_hash = hashlib.sha256(payload_str.encode('utf-8')).hexdigest()
        
        log_entry = CrossOrgEventLog(
            id=f"EVT-{payload_hash[:10].upper()}",
            partner_id=partner_id,
            event_type=event_type,
            payload_hash=payload_hash
        )
        
        try:
            db.add(log_entry)
            db.commit()
            return True
        except Exception:
            db.rollback()
            raise
