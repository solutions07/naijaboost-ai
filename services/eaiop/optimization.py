from sqlalchemy.orm import Session
from models import OptimizationRecommendation
import uuid

class AutonomousOptimizationEngine:
    """
    EAIOP Module 3: Autonomous Optimization Engine
    Continuously analyzes workflows and resources for cost/performance improvements.
    """
    
    @staticmethod
    def generate_recommendation(db: Session, tenant_id: str, title: str, description: str, category: str, score: float) -> str:
        """Stores a generated optimization recommendation to be simulated."""
        rec_id = f"OPT-{uuid.uuid4().hex[:8].upper()}"
        
        rec = OptimizationRecommendation(
            id=rec_id,
            tenant_id=tenant_id,
            title=title,
            description=description,
            category=category,
            confidence_score=score
        )
        
        try:
            db.add(rec)
            db.commit()
            return rec_id
        except Exception:
            db.rollback()
            raise
