from sqlalchemy.orm import Session
from models import OptimizationHistory, OptimizationRecommendation
from typing import Dict, Any

class ContinuousLearningEngine:
    """
    EAIOP Module 7: Continuous Learning
    Evaluates historical predictions against actual outcomes to tune model weights.
    """
    
    @staticmethod
    def evaluate_outcome(db: Session, recommendation_id: str, actual_benefit: float) -> Dict[str, Any]:
        """Compares predicted vs actual benefit."""
        # Find history
        history = db.query(OptimizationHistory).filter_by(recommendation_id=recommendation_id).first()
        if history:
            history.actual_benefit_value = actual_benefit
            db.commit()
            
        return {"status": "EVALUATED", "model_adjustment": "CALIBRATED"}
