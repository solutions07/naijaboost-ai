from sqlalchemy.orm import Session
from models import FederationPartner

class FederationGovernance:
    """
    EIFP Module 8: Federation Governance
    Audits and certifies trust levels for federated partners.
    """
    
    @staticmethod
    def suspend_partner(db: Session, partner_id: str) -> bool:
        """Suspends a federation link immediately if compliance drops below threshold."""
        partner = db.query(FederationPartner).filter_by(id=partner_id).first()
        if partner:
            partner.status = "SUSPENDED"
            db.commit()
            return True
        return False
