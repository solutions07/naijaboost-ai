from sqlalchemy.orm import Session
from models import FederationAgreement
import uuid
from datetime import datetime, timedelta

class EnterpriseFederationDigitalAgreementRegistry:
    """
    EIFP Module 12: Enterprise Federation Digital Agreement Registry (EFDAR)
    Maintains the legal and technical sharing agreements between federated partners.
    """
    
    @staticmethod
    def create_agreement(db: Session, partner_id: str, agreement_type: str, version: str, duration_days: int) -> str:
        """Registers a new formal federation agreement."""
        agreement_id = f"AGR-{uuid.uuid4().hex[:8].upper()}"
        eff_date = datetime.utcnow()
        exp_date = eff_date + timedelta(days=duration_days)
        
        agreement = FederationAgreement(
            id=agreement_id,
            partner_id=partner_id,
            agreement_type=agreement_type,
            version=version,
            effective_date=eff_date,
            expiration_date=exp_date,
            status="ACTIVE"
        )
        
        try:
            db.add(agreement)
            db.commit()
            return agreement_id
        except Exception:
            db.rollback()
            raise
