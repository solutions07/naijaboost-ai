import uuid
from sqlalchemy.orm import Session
from models import SLMRecord

class ServiceLevelManagement:
    """
    EPRR Module 7: Service Level Management (SLM)
    Manages SLIs, SLOs, and Error Budgets for the enterprise.
    """
    
    @staticmethod
    def record_sli(db: Session, service_name: str, sli_name: str, actual_value: float, slo_target: float) -> None:
        """
        Records a Service Level Indicator data point and calculates remaining Error Budget.
        """
        # Simplistic error budget calculation: if actual is worse than target, budget decreases
        # E.g. target=99.9%, actual=99.0%. Deficit = 0.9%
        deficit = slo_target - actual_value
        error_budget = max(0.0, 100.0 - (deficit if deficit > 0 else 0)) # highly simplified
        
        record = SLMRecord(
            id=f"SLM-{uuid.uuid4().hex[:10].upper()}",
            service_name=service_name,
            sli_name=sli_name,
            slo_target=slo_target,
            actual_value=actual_value,
            error_budget_remaining=error_budget
        )
        
        try:
            db.add(record)
            db.commit()
        except Exception:
            db.rollback()
            raise
