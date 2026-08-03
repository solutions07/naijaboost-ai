import logging
import uuid
from datetime import datetime
from typing import Dict, Any, Optional
from pydantic import BaseModel, Field
import json

logger = logging.getLogger(__name__)

class EnterpriseBusinessEvent(BaseModel):
    """Standardized internal business event format."""
    event_id: str = Field(default_factory=lambda: f"EVT-{uuid.uuid4().hex[:12].upper()}")
    event_type: str = Field(..., description="e.g. CampaignCreated, ProviderSelected")
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    correlation_id: Optional[str] = Field(None, description="Ties related events together (e.g. Campaign ID)")
    payload: Dict[str, Any] = Field(default_factory=dict)
    
class EnterpriseMessageBus:
    """
    Central Message Bus for all internal enterprise events.
    In a fully distributed environment, this bridges to Kafka/RabbitMQ/Redis PubSub.
    For this monolithic execution phase, it logs and allows in-memory subscribers.
    """
    _subscribers = {}

    @classmethod
    def subscribe(cls, event_type: str, callback: callable):
        if event_type not in cls._subscribers:
            cls._subscribers[event_type] = []
        cls._subscribers[event_type].append(callback)

    @classmethod
    def publish(cls, event: EnterpriseBusinessEvent) -> None:
        """
        Publishes the event to the infrastructure.
        Also acts as the Knowledge Capture entrypoint by logging metrics.
        """
        logger.info(f"[BUSINESS EVENT] {event.event_type} | Correlation: {event.correlation_id} | Payload: {json.dumps(event.payload)}")
        
        # Knowledge Capture: Here we could persist to a Data Lake or specialized Analytics DB.
        # For now, structured JSON logging serves as the knowledge capture mechanism.
        
        # Dispatch to synchronous subscribers (if any)
        if event.event_type in cls._subscribers:
            for callback in cls._subscribers[event.event_type]:
                try:
                    callback(event)
                except Exception as e:
                    logger.error(f"[BUSINESS EVENT ERROR] Subscriber failed processing {event.event_type}: {e}")
