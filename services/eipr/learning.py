import logging
from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy import Column, String, Float, Integer, DateTime
from datetime import datetime
from models import Base

logger = logging.getLogger(__name__)

class RoutingAnalytics(Base):
    __tablename__ = "routing_analytics"
    
    id = Column(String(50), primary_key=True)
    campaign_id = Column(String(50), nullable=False)
    requested_service = Column(String(100), nullable=False)
    selected_provider = Column(String(100), nullable=False)
    execution_result = Column(String(50), nullable=False) # success, network_error, auth_error
    completion_time_ms = Column(Float, nullable=True)
    profit_margin_projected = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class EIPRLearningEngine:
    """
    Persists routing analytics to improve future provider scoring.
    """

    @staticmethod
    def log_execution_result(
        db: Session,
        campaign_id: str,
        service_id: str,
        provider_name: str,
        result: str,
        profit_margin: float,
        completion_time_ms: Optional[float] = None
    ) -> None:
        """Logs the post-execution outcome for future learning adjustments."""
        try:
            import uuid
            record = RoutingAnalytics(
                id=f"EIPR-LRN-{uuid.uuid4().hex[:12].upper()}",
                campaign_id=campaign_id,
                requested_service=service_id,
                selected_provider=provider_name,
                execution_result=result,
                completion_time_ms=completion_time_ms,
                profit_margin_projected=profit_margin
            )
            db.add(record)
            db.commit()
            logger.debug(f"[EIPR Learning] Logged execution for {provider_name} ({result})")
        except Exception as e:
            db.rollback()
            logger.error(f"[EIPR Learning] Failed to log analytics: {e}")
