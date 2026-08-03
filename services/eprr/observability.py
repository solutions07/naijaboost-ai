from typing import Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import func
from models import SLMRecord, DisasterRecoveryAudit, ChaosTestRecord

class ResilienceObservability:
    """
    EPRR Module 8: Resilience Observability
    Aggregates resilience metrics.
    """
    
    @staticmethod
    def get_metrics(db: Session) -> Dict[str, Any]:
        """Calculates global resilience metrics."""
        
        dr_events = db.query(func.count(DisasterRecoveryAudit.id)).scalar() or 0
        chaos_tests = db.query(func.count(ChaosTestRecord.id)).scalar() or 0
        slm_records = db.query(func.count(SLMRecord.id)).scalar() or 0
        
        return {
            "circuit_breaker_trips_24h": 0, # Pulled from ResilienceManager in real system
            "retry_events_24h": 0,          # Pulled from RetryStrategy in real system
            "disaster_recovery_events_all_time": dr_events,
            "chaos_tests_executed": chaos_tests,
            "slm_data_points_tracked": slm_records
        }
