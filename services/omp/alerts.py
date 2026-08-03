import logging
import uuid
from sqlalchemy.orm import Session
from models import EnterpriseAlert

logger = logging.getLogger(__name__)

class EnterpriseAlertEngine:
    """
    OMP Module 3: Enterprise Alert Engine
    Generates and persists administrative alerts based on metric evaluations.
    """
    
    @staticmethod
    def emit_alert(db: Session, severity: str, source: str, message: str) -> None:
        """
        Records a new administrative alert.
        severity must be 'INFO', 'WARNING', or 'CRITICAL'
        """
        alert = EnterpriseAlert(
            id=f"ALT-{uuid.uuid4().hex[:10].upper()}",
            severity=severity.upper(),
            source_component=source,
            message=message
        )
        try:
            db.add(alert)
            db.commit()
            
            # Also emit to logs for external aggregators (Datadog/Splunk)
            if severity.upper() == "CRITICAL":
                logger.critical(f"[OMP ALERT] {source} | {message}")
            elif severity.upper() == "WARNING":
                logger.warning(f"[OMP ALERT] {source} | {message}")
            else:
                logger.info(f"[OMP ALERT] {source} | {message}")
                
        except Exception as e:
            db.rollback()
            logger.error(f"[OMP ALERT ENGINE] Failed to persist alert: {e}")

    @staticmethod
    def evaluate_thresholds(db: Session, metrics: dict) -> None:
        """
        Passive evaluation function called periodically by OMP cron/scheduler.
        """
        if metrics.get("campaign_failure_rate_percent", 0.0) > 10.0:
            EnterpriseAlertEngine.emit_alert(db, "CRITICAL", "Campaign Engine", "High Campaign Failure Rate detected (>10%)")
            
        if metrics.get("average_routing_time_ms", 0.0) > 500.0:
            EnterpriseAlertEngine.emit_alert(db, "WARNING", "EIPR", "Routing Latency exceeds 500ms threshold")
            
        if metrics.get("failover_count", 0) > 100:
            EnterpriseAlertEngine.emit_alert(db, "WARNING", "EIPR", "High Failover Volume detected")
