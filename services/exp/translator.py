import logging
from typing import Dict, Any, Optional
from services.bus import EnterpriseBusinessEvent

logger = logging.getLogger(__name__)

class ExperienceEventTranslator:
    """
    Layer 1: Translates raw Enterprise Business Events into customer-safe UI events.
    Strictly scrubs provider identifiers and internal orchestration telemetry.
    """
    
    @staticmethod
    def translate(event: EnterpriseBusinessEvent) -> Optional[Dict[str, Any]]:
        """
        Returns a dictionary representing the customer-friendly translation, or None if the event should be hidden.
        """
        base_payload = {
            "campaign_id": event.correlation_id,
            "timestamp": event.timestamp.isoformat(),
            "technical_event_type": event.event_type
        }
        
        # We explicitly map only the events the customer needs to see.
        if event.event_type == "CampaignCreated":
            return {**base_payload, "title": "Campaign Initiated", "message": "Your campaign has been successfully submitted.", "icon": "rocket"}
            
        elif event.event_type == "WalletReserved":
            # Mask technical 'reservation' into 'funds secured'
            return {**base_payload, "title": "Funds Secured", "message": "Campaign funds have been securely locked.", "icon": "lock"}
            
        elif event.event_type == "ProviderSelected":
            # SCURB PROVIDER NAME
            return {**base_payload, "title": "Engine Routing", "message": "NaijaBoost AI has selected the optimal processing route.", "icon": "cpu"}
            
        elif event.event_type == "ProviderDispatched":
            return {**base_payload, "title": "Processing Started", "message": "Your campaign is now actively being processed.", "icon": "play"}
            
        elif event.event_type == "ProviderAccepted":
            return {**base_payload, "title": "Route Confirmed", "message": "The processing route has accepted the order.", "icon": "check-circle"}
            
        elif event.event_type == "CampaignCompleted":
            return {**base_payload, "title": "Campaign Completed", "message": "Your campaign has been successfully fulfilled!", "icon": "star"}
            
        elif event.event_type == "CampaignFailed":
            return {**base_payload, "title": "Campaign Failed", "message": "We encountered an issue. Any deducted funds have been refunded.", "icon": "x-circle"}
            
        elif event.event_type == "WalletRefunded":
            return {**base_payload, "title": "Funds Refunded", "message": "Funds have been securely returned to your available balance.", "icon": "refresh-cw"}
            
        elif event.event_type == "FailoverTriggered":
            # We hide failovers from the customer, or spin it as an optimization.
            # "Re-optimizing Route"
            return {**base_payload, "title": "Route Optimization", "message": "Automatically adjusting route to ensure maximum speed and quality.", "icon": "zap"}
            
        # Hide purely technical events (WalletCommitted, ProviderFailed, ProviderCompleted)
        # We rely on CampaignCompleted and CampaignFailed for the customer state.
        return None
