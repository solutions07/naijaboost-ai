from typing import Dict, Any, List
from sqlalchemy.orm import Session
from .recommendations import AIRecommendationEngine
from .explanations import DecisionExplanationEngine
from .feedback import AIFeedbackEngine
from .quality import RecommendationQualityEngine
from .observability import AIObservability
from .safety import AISafetyGovernance

class AIServicesAPI:
    """
    EADP Module 5: AI Services API
    Standardized RESTful boundary exposing the EADP to Enterprise Dashboards.
    """
    
    @staticmethod
    def _verify_role(user_role: str, allowed_roles: List[str]):
        if user_role not in allowed_roles:
            raise PermissionError(f"EADP Access denied. Requires one of {allowed_roles}.")
            
    @staticmethod
    def request_recommendation(db: Session, user_role: str, rec_type: str, context_data: dict) -> Dict[str, Any]:
        """Requests a new AI Recommendation (e.g. Provider Optimization)."""
        AIServicesAPI._verify_role(user_role, ["executive", "analyst", "administrator"])
        
        # 1. Safety check (Module 7)
        clean_context = AISafetyGovernance.sanitize_context(context_data)
        
        # 2. Generate (Module 1)
        return AIRecommendationEngine.generate_recommendation(db, rec_type, clean_context)
        
    @staticmethod
    def get_explanation(db: Session, user_role: str, recommendation_id: str) -> Dict[str, Any]:
        """Retrieves the full evidence tree for a recommendation."""
        AIServicesAPI._verify_role(user_role, ["executive", "analyst", "administrator"])
        return DecisionExplanationEngine.get_explanation(db, recommendation_id)
        
    @staticmethod
    def submit_feedback(db: Session, user_role: str, recommendation_id: str, human_decision: str, impact: str = None) -> str:
        """Human-In-The-Loop explicit feedback."""
        if not AISafetyGovernance.verify_human_approval_controls(user_role):
            raise PermissionError("User lacks authorization to approve AI decisions.")
            
        # Module 4 & 9 (Feedback & Ledger)
        AIFeedbackEngine.capture_feedback(db, recommendation_id, human_decision, impact=impact)
        return f"Feedback '{human_decision}' captured successfully for {recommendation_id}."
        
    @staticmethod
    def get_insights(db: Session, user_role: str) -> Dict[str, Any]:
        """Retrieves AI observability and quality metrics."""
        AIServicesAPI._verify_role(user_role, ["executive", "administrator"])
        return {
            "quality": RecommendationQualityEngine.get_quality_metrics(db),
            "observability": AIObservability.get_observability_metrics(db)
        }
