from sqlalchemy.orm import Session
from models import ApprovalGate
import uuid

class AutonomousGovernance:
    """
    EAIOP Module 9: Autonomous Governance
    Provides safety brakes and human-in-the-loop overrides for EAIOP actions.
    """
    
    @staticmethod
    def create_approval_gate(db: Session, simulation_id: str, approver_role: str) -> str:
        """Halts execution until a specific role approves it."""
        gate_id = f"GATE-{uuid.uuid4().hex[:8].upper()}"
        
        gate = ApprovalGate(
            id=gate_id,
            simulation_id=simulation_id,
            approver_role=approver_role
        )
        
        try:
            db.add(gate)
            db.commit()
            return gate_id
        except Exception:
            db.rollback()
            raise
