from sqlalchemy.orm import Session
from models import EnterpriseOKR
import uuid
from datetime import datetime

class EnterpriseOKRFramework:
    """
    EAIOP Module 2: Enterprise Objective & OKR Framework (EOOF)
    Translates Goals into measurable Key Results.
    """
    
    @staticmethod
    def attach_okr(db: Session, goal_id: str, description: str, target_value: float, metric_unit: str, due_date: datetime) -> str:
        """Attaches a quantifiable OKR to an existing Goal."""
        okr_id = f"OKR-{uuid.uuid4().hex[:8].upper()}"
        
        okr = EnterpriseOKR(
            id=okr_id,
            goal_id=goal_id,
            description=description,
            target_value=target_value,
            metric_unit=metric_unit,
            due_date=due_date
        )
        
        try:
            db.add(okr)
            db.commit()
            return okr_id
        except Exception:
            db.rollback()
            raise
