from sqlalchemy.orm import Session
from models import PublisherProfile

class EnterpriseExtensionTrustFramework:
    """
    EEMP Module 12: Enterprise Extension Trust Framework (EETF)
    Defines trust levels (Internal, Certified, Verified, Community, Experimental) and their policies.
    """
    
    @staticmethod
    def evaluate_trust_level(db: Session, publisher_id: str) -> str:
        """Determines the effective trust level of a publisher, which influences installation warnings."""
        profile = db.query(PublisherProfile).filter_by(id=publisher_id).first()
        if not profile:
            return "EXPERIMENTAL"
            
        if profile.verification_status == "INTERNAL":
            return "INTERNAL"
        if profile.verification_status == "CERTIFIED":
            return "CERTIFIED_PARTNER"
        if profile.verification_status == "VERIFIED":
            return "VERIFIED_PUBLISHER"
            
        return "COMMUNITY_PUBLISHER"
