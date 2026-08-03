import logging
import uuid
from sqlalchemy.orm import Session
from models import HealthSnapshot, OperationalEvent

logger = logging.getLogger(__name__)

class AuditRetentionEngine:
    """
    OMP Module 6: Audit & Retention
    Persists health snapshots and handles operational logs.
    """
    
    @staticmethod
    def capture_health_snapshot(db: Session, component: str, status: str, latency: float, error_count: int, throughput: float = 0.0) -> None:
        """
        Records a point-in-time health snapshot for historical graphing.
        """
        snapshot = HealthSnapshot(
            id=f"HS-{uuid.uuid4().hex[:12].upper()}",
            component_name=component,
            status=status,
            latency_ms=latency,
            error_count=error_count,
            throughput=throughput
        )
        try:
            db.add(snapshot)
            db.commit()
        except Exception as e:
            db.rollback()
            logger.error(f"[OMP AUDIT] Failed to save Health Snapshot: {e}")

    @staticmethod
    def log_operational_event(db: Session, event_type: str, description: str, payload: dict = None) -> None:
        """
        Records an administrative operational event (e.g. Server Restart, Config Change).
        """
        event = OperationalEvent(
            id=f"OP-{uuid.uuid4().hex[:10].upper()}",
            event_type=event_type,
            description=description,
            metadata_payload=payload
        )
        try:
            db.add(event)
            db.commit()
        except Exception as e:
            db.rollback()
            logger.error(f"[OMP AUDIT] Failed to save Operational Event: {e}")
