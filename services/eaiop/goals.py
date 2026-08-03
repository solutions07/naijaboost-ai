from sqlalchemy.orm import Session
from models import EnterpriseGoal
import uuid

class EnterpriseGoalManagement:
    """
    EAIOP Module 1: Enterprise Goal Management
    Manages Strategic Goals, Dependencies, and Hierarchy.
    """
    
    @staticmethod
    def create_goal(db: Session, tenant_id: str, name: str, level: str, owner_id: str, parent_id: str = None) -> str:
        """Creates a hierarchical goal."""
        goal_id = f"GOAL-{uuid.uuid4().hex[:8].upper()}"
        
        goal = EnterpriseGoal(
            id=goal_id,
            tenant_id=tenant_id,
            name=name,
            level=level,
            owner_id=owner_id,
            parent_goal_id=parent_id
        )
        
        try:
            db.add(goal)
            db.commit()
            return goal_id
        except Exception:
            db.rollback()
            raise
