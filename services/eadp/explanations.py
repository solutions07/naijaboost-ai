from typing import Dict, Any
from sqlalchemy.orm import Session
from models import AIRecommendation

class DecisionExplanationEngine:
    """
    EADP Module 2: Decision Explanation Engine
    Hydrates and formats the "Why" behind any AI Recommendation for Human Review.
    """
    
    @staticmethod
    def get_explanation(db: Session, recommendation_id: str) -> Dict[str, Any]:
        """
        Retrieves the structured explanation for a stored recommendation.
        """
        rec = db.query(AIRecommendation).filter(AIRecommendation.id == recommendation_id).first()
        if not rec:
            raise ValueError(f"Recommendation {recommendation_id} not found.")
            
        return {
            "decision_identifier": rec.id,
            "confidence_score": rec.confidence_score,
            "reasoning_summary": rec.reasoning_summary,
            "supporting_evidence": "Refer to EIP metrics snapshot at time of inference.", # Placeholder for full evidence graph
            "model_version": rec.model_version,
            "timestamp": rec.created_at.isoformat()
        }
