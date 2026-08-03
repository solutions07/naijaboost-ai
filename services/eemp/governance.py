from sqlalchemy.orm import Session
from models import MarketplaceListing

class MarketplaceGovernance:
    """
    EEMP Module 6: Marketplace Governance
    Controls Certification workflows and compliance of the extensions.
    """
    
    @staticmethod
    def certify_listing(db: Session, listing_id: str, compliance_score: float) -> bool:
        """Approves a listing for public visibility if it meets compliance."""
        listing = db.query(MarketplaceListing).filter_by(id=listing_id).first()
        if not listing:
            raise ValueError("Listing not found")
            
        if compliance_score < 80.0:
            listing.status = "DELISTED"
            db.commit()
            raise PermissionError("Extension failed compliance certification and was delisted.")
            
        listing.status = "PUBLISHED"
        db.commit()
        return True
