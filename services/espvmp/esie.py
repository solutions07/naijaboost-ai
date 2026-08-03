from sqlalchemy.orm import Session
from models import StrategicInsight
import uuid

class EnterpriseStrategyIntelligenceEngine:
    """
    ESPVMP Module 11: Enterprise Strategy Intelligence Engine (ESIE)
    Leverages AI to detect strategy drift, model scenarios, and generate executive recommendations.
    """
    
    @staticmethod
    def generate_strategic_insight(db: Session, opportunity: float, drift: float, recommendation: str, priority: str) -> str:
        """Logs an AI-generated insight regarding corporate strategy."""
        i_id = f"SINS-{uuid.uuid4().hex[:8].upper()}"
        
        insight = StrategicInsight(
            id=i_id,
            opportunity_score=opportunity,
            strategy_drift_score=drift,
            strategic_recommendation=recommendation,
            executive_priority_level=priority
        )
        
        try:
            db.add(insight)
            db.commit()
            return i_id
        except Exception:
            db.rollback()
            raise
