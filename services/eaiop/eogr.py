from sqlalchemy.orm import Session
from models import OptimizationHistory
import uuid

class EnterpriseOptimizationGovernanceRegistry:
    """
    EAIOP Module 12: Enterprise Optimization Governance Registry (EOGR)
    Tracks the full lifecycle of an optimization, including execution success and rollbacks.
    """
    
    @staticmethod
    def register_execution(db: Session, tenant_id: str, recommendation_id: str, status: str) -> str:
        """Logs the final execution status (e.g. SUCCESS or ROLLED_BACK) of an approved optimization."""
        hist_id = f"HIST-{uuid.uuid4().hex[:8].upper()}"
        
        hist = OptimizationHistory(
            id=hist_id,
            tenant_id=tenant_id,
            recommendation_id=recommendation_id,
            execution_status=status
        )
        
        try:
            db.add(hist)
            db.commit()
            return hist_id
        except Exception:
            db.rollback()
            raise
