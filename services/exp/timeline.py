import logging
import uuid
from sqlalchemy.orm import Session
from models import ActivityTimelineRecord, Campaign

logger = logging.getLogger(__name__)

class ActivityTimelineEngine:
    """
    Layer 1: Customer Activity Timeline.
    Responsible for persisting translated UI events into the chronological database ledger.
    """
    
    @staticmethod
    def record_event(db: Session, translated_event: dict) -> None:
        """
        Saves a translated event into the ActivityTimelineRecord table.
        """
        campaign_id = translated_event.get("campaign_id")
        if not campaign_id:
            return
            
        # We need the user_id to correctly associate the timeline record
        campaign = db.query(Campaign).filter(Campaign.id == campaign_id).first()
        if not campaign:
            return
            
        record = ActivityTimelineRecord(
            id=f"TL-{uuid.uuid4().hex[:12].upper()}",
            user_id=campaign.user_id,
            campaign_id=campaign_id,
            event_type=translated_event["technical_event_type"],
            human_readable_title=translated_event["title"],
            human_readable_message=translated_event["message"],
            icon=translated_event["icon"]
        )
        try:
            db.add(record)
            db.commit()
            logger.debug(f"[EXP Timeline] Recorded '{translated_event['title']}' for Campaign {campaign_id}")
        except Exception as e:
            db.rollback()
            logger.error(f"[EXP Timeline] Failed to record timeline event: {e}")
