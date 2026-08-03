import logging
from typing import Dict, Any
from .models import EnterpriseEvent

logger = logging.getLogger(__name__)

class EnterpriseEventBus:
    """
    Abstracted Internal Event Bus Publisher for NaijaBoost AI.
    Currently acts as an interface that can later be wired to Redis PubSub, RabbitMQ, or Celery.
    """

    @staticmethod
    def publish(event: EnterpriseEvent) -> bool:
        """
        Publishes the normalized EnterpriseEvent to internal subscribers via the EnterpriseMessageBus.
        """
        from services.bus import EnterpriseMessageBus, EnterpriseBusinessEvent
        try:
            business_event = EnterpriseBusinessEvent(
                event_type=event.event_type,
                correlation_id=event.campaign_id or event.order_id,
                payload={
                    "provider": event.provider,
                    "order_id": event.order_id,
                    "provider_event_id": event.provider_event_id,
                    "normalized_data": event.normalized_data
                }
            )
            EnterpriseMessageBus.publish(business_event)
            logger.info(f"[EEG EVENT BUS] Bridged Event to EnterpriseMessageBus: {event.event_type} | Order: {event.order_id}")
            return True
            
        except Exception as e:
            logger.error(f"[EEG EVENT BUS] Failed to publish event {event.event_id}: {e}")
            return False
