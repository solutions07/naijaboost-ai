from sqlalchemy.orm import Session
from models import SolutionLifecycleEvent
import uuid

class EnterpriseSolutionLifecycleManager:
    """
    EISF Module 11: Enterprise Solution Lifecycle Manager (ESLM)
    Orchestrates the formal stages of an industry solution from Draft through Retirement.
    """
    
    @staticmethod
    def transition_stage(db: Session, template_id: str, new_stage: str, approved_by: str, summary: str) -> str:
        """Transitions a Solution Template to a new lifecycle stage."""
        event_id = f"LCE-{uuid.uuid4().hex[:8].upper()}"
        
        event = SolutionLifecycleEvent(
            id=event_id,
            template_id=template_id,
            stage=new_stage,
            approved_by=approved_by,
            change_summary=summary
        )
        
        try:
            db.add(event)
            db.commit()
            return event_id
        except Exception:
            db.rollback()
            raise
