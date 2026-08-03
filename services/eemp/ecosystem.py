from sqlalchemy.orm import Session
from models import PublisherProfile

class EcosystemGovernance:
    """
    EEMP Module 10: Ecosystem Governance
    Manages the reputation and verification of 3rd Party Publishers.
    """
    
    @staticmethod
    def verify_publisher(db: Session, publisher_id: str) -> bool:
        """Marks a publisher as VERIFIED after completing KYC checks."""
        profile = db.query(PublisherProfile).filter_by(id=publisher_id).first()
        if not profile:
            raise ValueError("Publisher not found")
            
        profile.verification_status = "VERIFIED"
        db.commit()
        return True
