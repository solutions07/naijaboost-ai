from sqlalchemy.orm import Session
from models import FederationTrustScore
import uuid

class EnterpriseFederationTrustEngine:
    """
    EIFP Module 11: Enterprise Federation Trust Engine (EFTE)
    Calculates dynamic trust scores based on behavioral risk and security posture assessments.
    """
    
    @staticmethod
    def evaluate_partner_trust(db: Session, partner_id: str, new_score: float, reason: str = None) -> str:
        """Updates the trust score for a partner. Auto-suspends if critical."""
        score_id = f"TRUST-{uuid.uuid4().hex[:8].upper()}"
        trust_lvl = "HIGH"
        
        if new_score < 50:
            trust_lvl = "CRITICAL"
        elif new_score < 75:
            trust_lvl = "LOW"
        elif new_score < 90:
            trust_lvl = "MEDIUM"
            
        trust = FederationTrustScore(
            id=score_id,
            partner_id=partner_id,
            score=new_score,
            trust_level=trust_lvl,
            suspension_reason=reason if trust_lvl == "CRITICAL" else None
        )
        
        try:
            db.add(trust)
            db.commit()
            return score_id
        except Exception:
            db.rollback()
            raise
