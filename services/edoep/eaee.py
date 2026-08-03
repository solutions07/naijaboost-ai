from sqlalchemy.orm import Session
from models import AdaptiveWorkflowRevision
import uuid

class EnterpriseAdaptiveExecutionEngine:
    """
    EDOEP Module 12: Enterprise Adaptive Execution Engine (EAEE)
    Autonomously optimizes running workflows, redistributes tasks, and averts SLA failures.
    """
    
    @staticmethod
    def apply_adaptive_optimization(db: Session, workflow_id: str, capacity_impact: float, score: float) -> str:
        """Records an automated execution optimization applied to a live workflow."""
        r_id = f"AOPT-{uuid.uuid4().hex[:8].upper()}"
        
        revision = AdaptiveWorkflowRevision(
            id=r_id,
            workflow_id=workflow_id,
            capacity_impact=capacity_impact,
            optimization_score=score,
            applied=True
        )
        
        try:
            db.add(revision)
            db.commit()
            return r_id
        except Exception:
            db.rollback()
            raise
