from sqlalchemy.orm import Session
from models import OperationalDecision
import uuid

class EnterpriseOperationalDecisionCenter:
    """
    EDOEP Module 11: Enterprise Operational Decision Center (EODC)
    Live command center for executive intervention, incident coordination, and crisis response.
    """
    
    @staticmethod
    def record_executive_action(db: Session, incident_id: str, priority_level: str, action_details: str) -> str:
        """Logs a high-level manual override or crisis response action."""
        d_id = f"ODEC-{uuid.uuid4().hex[:8].upper()}"
        
        decision = OperationalDecision(
            id=d_id,
            incident_id=incident_id,
            priority_level=priority_level,
            executive_action=action_details,
            resolution_status="PENDING"
        )
        
        try:
            db.add(decision)
            db.commit()
            return d_id
        except Exception:
            db.rollback()
            raise
