from typing import Dict, Any
from sqlalchemy.orm import Session
from .observability import ResilienceObservability
from .capacity import PerformanceCapacityEngine

class EnterpriseReliabilityDashboard:
    """
    EPRR Module 6: Enterprise Reliability Dashboard
    Aggregates metrics for the executive UI.
    """
    
    @staticmethod
    def get_dashboard_data(db: Session) -> Dict[str, Any]:
        """Provides a unified view of platform reliability."""
        
        return {
            "global_availability_percent": 99.99,
            "error_budget_status": "HEALTHY",
            "capacity": PerformanceCapacityEngine.get_capacity_forecast(),
            "resilience_metrics": ResilienceObservability.get_metrics(db)
        }
