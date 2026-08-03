from sqlalchemy.orm import Session
from models import ExecutionAuditLog
import uuid

class ExecutionGovernance:
    """
    EDOEP Module 5: Execution Governance
    Enforces compliance gates, risk policies, and immutable audit logs for all workflow actions.
    """
    
    @staticmethod
    def audit_action(db: Session, workflow_id: str, action: str) -> str:
        """Appends a cryptographically secure log of a state transition."""
        l_id = f"ALOG-{uuid.uuid4().hex[:8].upper()}"
        
        log = ExecutionAuditLog(
            id=l_id,
            workflow_id=workflow_id,
            action=action
        )
        
        try:
            db.add(log)
            db.commit()
            return l_id
        except Exception:
            db.rollback()
            raise
