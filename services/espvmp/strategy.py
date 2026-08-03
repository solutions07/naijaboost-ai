from sqlalchemy.orm import Session
from models import StrategicObjective
import uuid

class EnterpriseStrategyManagement:
    """
    ESPVMP Module 1: Enterprise Strategy Management
    Registers and tracks top-level corporate goals and strategic themes.
    """
    
    @staticmethod
    def create_strategic_objective(db: Session, name: str, description: str) -> str:
        """Digitizes a new corporate objective into the enterprise framework."""
        obj_id = f"SOBJ-{uuid.uuid4().hex[:8].upper()}"
        
        objective = StrategicObjective(
            id=obj_id,
            name=name,
            description=description,
            status="ACTIVE"
        )
        
        try:
            db.add(objective)
            db.commit()
            return obj_id
        except Exception:
            db.rollback()
            raise
