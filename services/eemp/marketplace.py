from typing import List, Dict, Any
from sqlalchemy.orm import Session
from models import MarketplaceListing, ExtensionRecord

class EnterpriseMarketplace:
    """
    EEMP Module 4: Enterprise Marketplace
    Registry for discovering, searching, and managing listings.
    """
    
    @staticmethod
    def publish_extension(db: Session, extension_id: str, category: str, price_tier: str) -> str:
        """Publishes an approved extension to the Marketplace."""
        listing = MarketplaceListing(
            id=f"LST-{extension_id}",
            extension_id=extension_id,
            category=category,
            price_tier=price_tier,
            status="PENDING_REVIEW"
        )
        
        try:
            db.add(listing)
            db.commit()
            return listing.id
        except Exception:
            db.rollback()
            raise
            
    @staticmethod
    def search_marketplace(db: Session, query: str = None, category: str = None) -> List[Dict[str, Any]]:
        """Searches the marketplace for active listings."""
        # Simple mock implementation
        query_obj = db.query(MarketplaceListing).filter_by(status="PUBLISHED")
        if category:
            query_obj = query_obj.filter_by(category=category)
            
        return [{"id": l.id, "extension_id": l.extension_id, "rating": l.average_rating} for l in query_obj.all()]
