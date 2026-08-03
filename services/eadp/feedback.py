import uuid
from sqlalchemy.orm import Session
from models import AIFeedbackRecord
from .ledger import EnterpriseDecisionLedger

class AIFeedbackEngine:
    """
    EADP Module 4: AI Feedback Engine
    Captures Human feedback and down-stream business impacts for future ML training.
    """
    
    @staticmethod
    def capture_feedback(db: Session, recommendation_id: str, human_decision: str, accuracy_score: float = None, impact: str = None) -> None:
        """
        Records human feedback and writes to the Decision Ledger.
        """
        # 1. Record the immutable decision in the ledger (Module 9)
        EnterpriseDecisionLedger.record_decision(db, recommendation_id, human_decision, outcome=impact)
        
        # 2. Record the specific AI Feedback for the training loop (Module 4)
        feedback = AIFeedbackRecord(
            id=f"FB-{uuid.uuid4().hex[:10].upper()}",
            recommendation_id=recommendation_id,
            accuracy_score=accuracy_score,
            business_impact=impact
        )
        try:
            db.add(feedback)
            db.commit()
        except Exception:
            db.rollback()
            raise
