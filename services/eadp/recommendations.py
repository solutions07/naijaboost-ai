import uuid
from typing import Dict, Any
from sqlalchemy.orm import Session
from models import AIRecommendation
from .models_mgmt import ModelManagement
from .policy import EnterpriseAIPolicyEngine

class AIRecommendationEngine:
    """
    EADP Module 1: AI Recommendation Engine
    Produces heuristic and AI-assisted recommendations.
    Never executes business logic directly.
    """
    
    @staticmethod
    def generate_recommendation(db: Session, rec_type: str, context_data: dict) -> Dict[str, Any]:
        """
        Simulates an AI Inference call generating a recommendation.
        In production, this would dispatch to the configured LLM.
        """
        config = ModelManagement.get_model_config(rec_type)
        
        # Stub Inference Result
        if rec_type == "ProviderSelection":
            payload = {"action": "shift_traffic", "target_provider": "NewSMM", "reason": "Latency spike in current provider"}
            confidence = 0.88
            reasoning = "Traffic shift recommended due to 500ms latency threshold breach in Primary Provider."
            evidence = {"latency": 550, "threshold": 500}
        else:
            payload = {"action": "review", "target": "unknown"}
            confidence = 0.50
            reasoning = "Standard review recommended."
            evidence = {}
            
        # 1. Policy Engine Validation (Module 3)
        policy_result = EnterpriseAIPolicyEngine.evaluate_recommendation_safety(rec_type, payload)
        if "REJECTED" in policy_result:
            confidence = 0.0 # Nullify confidence if policy fails
            reasoning = f"POLICY OVERRIDE: {policy_result}"
            
        rec_id = f"REC-{uuid.uuid4().hex[:10].upper()}"
        
        # 2. Persist to DB
        rec = AIRecommendation(
            id=rec_id,
            recommendation_type=rec_type,
            payload=payload,
            confidence_score=confidence,
            reasoning_summary=reasoning,
            model_version=config["model_version"],
            status="PENDING"
        )
        try:
            db.add(rec)
            db.commit()
        except Exception:
            db.rollback()
            raise
            
        # Return Explanation Payload (Module 2 overlap)
        return {
            "decision_id": rec_id,
            "recommendation_type": rec_type,
            "payload": payload,
            "confidence_score": confidence,
            "reasoning_summary": reasoning,
            "supporting_evidence": evidence,
            "model_version": config["model_version"],
            "policy_result": policy_result
        }
