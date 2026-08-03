import uuid
from sqlalchemy.orm import Session
from models import DecisionLedgerRecord, AIRecommendation

class EnterpriseDecisionLedger:
    """
    EADP Module 9: Enterprise Decision Ledger
    The immutable system of record for AI-assisted decisions.
    """
    
    @staticmethod
    def record_decision(db: Session, recommendation_id: str, human_decision: str, outcome: str = None) -> str:
        """
        Creates an immutable ledger entry when a human accepts/rejects a recommendation.
        human_decision must be 'ACCEPTED', 'REJECTED', or 'MODIFIED'.
        """
        rec = db.query(AIRecommendation).filter(AIRecommendation.id == recommendation_id).first()
        if not rec:
            raise ValueError(f"Cannot record decision for unknown recommendation {recommendation_id}")
            
        ledger_id = f"DL-{uuid.uuid4().hex[:12].upper()}"
        
        # We re-evaluate the policy to ensure the recommendation was valid at the time of Human Approval
        from .policy import EnterpriseAIPolicyEngine
        policy_eval = EnterpriseAIPolicyEngine.evaluate_recommendation_safety(rec.recommendation_type, rec.payload)
        
        entry = DecisionLedgerRecord(
            id=ledger_id,
            recommendation_id=recommendation_id,
            human_decision=human_decision.upper(),
            final_outcome=outcome,
            evidence_references={"confidence": rec.confidence_score, "reason": rec.reasoning_summary},
            policy_evaluation_result=policy_eval
        )
        
        # Update Recommendation Status
        rec.status = human_decision.upper()
        
        try:
            db.add(entry)
            db.commit()
            return ledger_id
        except Exception:
            db.rollback()
            raise
