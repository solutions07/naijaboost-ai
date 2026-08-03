from sqlalchemy.orm import Session
from models import SimulationLog
import uuid

class EnterprisePolicySimulationEngine:
    """
    EAIOP Module 6: Enterprise Policy Simulation Engine (EPSE)
    Validates if an optimization breaches security or operational compliance, outputting risk scores.
    """
    
    @staticmethod
    def log_simulation(db: Session, recommendation_id: str, benefit: float, risk: float, is_reversible: bool) -> str:
        """Stores the result of a simulation."""
        sim_id = f"SIM-{uuid.uuid4().hex[:10].upper()}"
        
        # Policy logic: If risk is > 0.5, we require human approval
        decision = "PROCEED" if risk < 0.5 else "REQUIRES_APPROVAL"
        
        sim = SimulationLog(
            id=sim_id,
            recommendation_id=recommendation_id,
            predicted_benefit_value=benefit,
            predicted_risk_score=risk,
            is_reversible=is_reversible,
            final_decision=decision
        )
        
        try:
            db.add(sim)
            db.commit()
            return sim_id
        except Exception:
            db.rollback()
            raise
