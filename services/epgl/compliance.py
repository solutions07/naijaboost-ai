import uuid
from typing import Dict, Any
from sqlalchemy.orm import Session
from models import GovernanceAudit

class ComplianceAuditEngine:
    """
    EPGL Module 8: Compliance & Audit
    Records immutable logs of governance actions.
    """
    
    @staticmethod
    def log_action(db: Session, action_type: str, entity_id: str, performed_by: str, details: Dict[str, Any] = None) -> str:
        """Records an action in the immutable ledger."""
        audit_id = f"AUD-{uuid.uuid4().hex[:10].upper()}"
        
        record = GovernanceAudit(
            id=audit_id,
            action_type=action_type,
            entity_id=entity_id,
            performed_by=performed_by,
            details=details or {}
        )
        
        try:
            db.add(record)
            db.commit()
            return audit_id
        except Exception:
            db.rollback()
            raise
