from typing import List, Dict, Any
from sqlalchemy.orm import Session
from models import ActivityTimelineRecord, Campaign, Order
from services.exp.ai import AIExperienceService

class ExperienceAPI:
    """
    Layer 3: Experience API.
    The single integration point for all frontend/customer dashboard requests.
    Strictly scrubs all internal/technical details.
    """
    
    @staticmethod
    def get_campaign_timeline(db: Session, campaign_id: str, user_id: str) -> List[Dict[str, Any]]:
        """
        Returns the chronological history of the campaign for the customer timeline.
        """
        records = db.query(ActivityTimelineRecord).filter(
            ActivityTimelineRecord.campaign_id == campaign_id,
            ActivityTimelineRecord.user_id == user_id
        ).order_by(ActivityTimelineRecord.created_at.asc()).all()
        
        return [
            {
                "id": r.id,
                "title": r.human_readable_title,
                "message": r.human_readable_message,
                "icon": r.icon,
                "timestamp": r.created_at.isoformat()
            }
            for r in records
        ]

    @staticmethod
    def get_campaign_status(db: Session, campaign_id: str, user_id: str) -> Dict[str, Any]:
        """
        Returns the real-time status of the campaign securely.
        Provider implementations and internal IDs are completely hidden.
        """
        campaign = db.query(Campaign).filter(
            Campaign.id == campaign_id,
            Campaign.user_id == user_id
        ).first()
        
        if not campaign:
            raise ValueError("Campaign not found or unauthorized.")
            
        # Optional AI Summary
        ai_summary = AIExperienceService.generate_campaign_summary(campaign_id)
            
        # We join on order just to get quantities, but mask everything else
        order = db.query(Order).filter(Order.campaign_id == campaign_id).first()
        quantity = order.quantity if order else 0
        
        return {
            "campaign_id": campaign.id,
            "target_url": campaign.target_url,
            "status": campaign.status,
            "quantity_ordered": quantity,
            "created_at": campaign.created_at.isoformat(),
            "ai_insights": ai_summary
        }
