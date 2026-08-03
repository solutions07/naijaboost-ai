from sqlalchemy.orm import Session
from models import HumanApproval
import uuid

class HumanAICollaborationEngine:
    """
    EDOEP Module 2: Human-AI Collaboration Engine
    Handles shared work queues, escalations, and human approval gates for AI operations.
    """
    
    @staticmethod
    def request_human_approval(db: Session, task_id: str, required_role: str) -> str:
        """Escalates an automated task to a human queue for explicit cryptographic sign-off."""
        a_id = f"APPR-{uuid.uuid4().hex[:8].upper()}"
        
        approval = HumanApproval(
            id=a_id,
            task_id=task_id,
            approver_role=required_role,
            decision="PENDING"
        )
        
        try:
            db.add(approval)
            db.commit()
            return a_id
        except Exception:
            db.rollback()
            raise
