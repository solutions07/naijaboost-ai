from sqlalchemy.orm import Session
from models import FederationPartner
import uuid

class FederationRegistry:
    """
    EIFP Module 1: Enterprise Federation Registry
    Maintains trust boundaries and metadata for external enterprise partners.
    """
    
    @staticmethod
    def register_partner(db: Session, name: str, domain: str, public_key: str) -> str:
        """Registers a new external organization into the federation trust list."""
        partner_id = f"PARTNER-{uuid.uuid4().hex[:8].upper()}"
        
        partner = FederationPartner(
            id=partner_id,
            name=name,
            domain=domain,
            public_key=public_key,
            status="ACTIVE"
        )
        
        try:
            db.add(partner)
            db.commit()
            return partner_id
        except Exception:
            db.rollback()
            raise
