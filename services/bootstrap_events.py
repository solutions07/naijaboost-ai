import logging
from sqlalchemy.orm import Session
from services.bus import EnterpriseMessageBus
from services.campaign_subscriber import CampaignEventSubscriber

logger = logging.getLogger(__name__)

def bootstrap_enterprise_events(db: Session):
    """
    Wires up the synchronous event listeners for the monolithic Enterprise Platform Phase.
    """
    logger.info("Bootstrapping Enterprise Event Subscribers...")
    
    # We wrap the subscriber to inject the DB session
    def _handle_event(event):
        CampaignEventSubscriber.handle_enterprise_event(db, event)
        
    def _handle_exp(event):
        from services.exp.translator import ExperienceEventTranslator
        from services.exp.timeline import ActivityTimelineEngine
        from services.exp.notifications import NotificationDispatcher
        
        # 1. Translate
        translated = ExperienceEventTranslator.translate(event)
        if not translated:
            return # Silent drop for purely technical events
            
        # 2. Record to Timeline
        ActivityTimelineEngine.record_event(db, translated)
        
        # 3. Dispatch Notification
        NotificationDispatcher.dispatch(db, translated)
        
    # Subscribe to provider completion events from EEG for Wallet Settlement
    EnterpriseMessageBus.subscribe("order_completed", _handle_event)
    EnterpriseMessageBus.subscribe("order_failed", _handle_event)
    EnterpriseMessageBus.subscribe("partial_completion", _handle_event)
    
    # Subscribe EXP to ALL events
    all_events = [
        "CampaignCreated", "ProviderSelected", "ProviderDispatched", "FailoverTriggered",
        "WalletReserved", "WalletCommitted", "WalletRefunded", "ProviderAccepted",
        "ProviderFailed", "ProviderCompleted", "CampaignCompleted", "CampaignFailed",
        "order_completed", "order_failed", "partial_completion"
    ]
    for ev in all_events:
        EnterpriseMessageBus.subscribe(ev, _handle_exp)
    
    logger.info("Enterprise Event Subscribers registered successfully.")
