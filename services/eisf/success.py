from sqlalchemy.orm import Session
from models import SuccessMetric
import uuid

class CustomerSuccessManager:
    """
    EISF Module 8: Customer Success
    Monitors adoption and tenant health post-deployment.
    """
    
    @staticmethod
    def log_health(db: Session, tenant_id: str, deployment_id: str, health_score: float, adoption_rate: float) -> str:
        """Logs the usage analytics and overall health of an installed solution."""
        metric_id = f"SM-{uuid.uuid4().hex[:8].upper()}"
        
        metric = SuccessMetric(
            id=metric_id,
            tenant_id=tenant_id,
            deployment_id=deployment_id,
            health_score=health_score,
            adoption_rate=adoption_rate
        )
        
        try:
            db.add(metric)
            db.commit()
            return metric_id
        except Exception:
            db.rollback()
            raise
