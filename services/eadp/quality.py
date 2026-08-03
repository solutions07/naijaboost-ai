from typing import Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import func
from models import AIFeedbackRecord, DecisionLedgerRecord

class RecommendationQualityEngine:
    """
    EADP Module 10: Recommendation Quality Engine
    Continuously measures the effectiveness of the AI models.
    """
    
    @staticmethod
    def get_quality_metrics(db: Session) -> Dict[str, Any]:
        """
        Calculates acceptance rates, accuracy, and human override statistics.
        """
        total_decisions = db.query(func.count(DecisionLedgerRecord.id)).scalar() or 0
        accepted = db.query(func.count(DecisionLedgerRecord.id)).filter(
            DecisionLedgerRecord.human_decision == "ACCEPTED"
        ).scalar() or 0
        rejected = db.query(func.count(DecisionLedgerRecord.id)).filter(
            DecisionLedgerRecord.human_decision == "REJECTED"
        ).scalar() or 0
        
        avg_accuracy = db.query(func.avg(AIFeedbackRecord.accuracy_score)).scalar() or 0.0
        
        acceptance_rate = (accepted / total_decisions * 100) if total_decisions > 0 else 0.0
        override_rate = (rejected / total_decisions * 100) if total_decisions > 0 else 0.0
        
        return {
            "total_decisions_tracked": total_decisions,
            "acceptance_rate_percent": round(acceptance_rate, 2),
            "human_override_rate_percent": round(override_rate, 2),
            "average_accuracy_score": round(avg_accuracy, 2)
        }
