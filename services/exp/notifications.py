import logging
from sqlalchemy.orm import Session
from datetime import datetime
from models import CustomerNotificationPreference, Campaign

logger = logging.getLogger(__name__)

class NotificationDispatcher:
    """
    Layer 1: Dispatches multi-channel alerts based on Customer Preferences.
    Currently mocked as logger output for Phase 12 architecture.
    """
    
    @staticmethod
    def _is_quiet_hours(prefs: CustomerNotificationPreference) -> bool:
        if not prefs.quiet_hours_start or not prefs.quiet_hours_end:
            return False
        # Simplified quiet hours check for demonstration
        now = datetime.utcnow().strftime("%H:%M")
        if prefs.quiet_hours_start <= now or now <= prefs.quiet_hours_end:
            return True
        return False

    @staticmethod
    def dispatch(db: Session, translated_event: dict) -> None:
        """
        Consults preferences and dispatches the notification.
        """
        campaign_id = translated_event.get("campaign_id")
        if not campaign_id:
            return
            
        campaign = db.query(Campaign).filter(Campaign.id == campaign_id).first()
        if not campaign:
            return
            
        prefs = db.query(CustomerNotificationPreference).filter(CustomerNotificationPreference.user_id == campaign.user_id).first()
        
        # Default behavior if no prefs set: send email and push
        email_enabled = prefs.email_enabled if prefs else True
        sms_enabled = prefs.sms_enabled if prefs else False
        push_enabled = prefs.push_enabled if prefs else True
        
        if prefs and NotificationDispatcher._is_quiet_hours(prefs):
            logger.info(f"[EXP Notification] Suppressing alerts for User {campaign.user_id} due to Quiet Hours.")
            return

        title = translated_event["title"]
        msg = translated_event["message"]
        
        # In a real implementation, these would trigger SendGrid, Twilio, or FCM SDKs asynchronously
        if email_enabled:
            logger.info(f"[EXP Notification] ✉️  EMAIL to {campaign.user_id} | {title} | {msg}")
            
        if sms_enabled:
            logger.info(f"[EXP Notification] 📱 SMS to {campaign.user_id} | {title} | {msg}")
            
        if push_enabled:
            logger.info(f"[EXP Notification] 🔔 PUSH to {campaign.user_id} | {title} | {msg}")
