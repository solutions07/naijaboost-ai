from typing import Dict, Any
from sqlalchemy.orm import Session
from .dashboard import EnterpriseHealthDashboard
from .metrics import LiveMetricsEngine
from .console import OperationsConsole
from .readiness import PlatformReadinessEngine
from .dependencies import EnterpriseDependencyMap

class ObservabilityAPI:
    """
    OMP Module 5: Observability API
    Exposes clean interfaces for Health, Metrics, Alerts, and Diagnostics to the future Admin Dashboard.
    """
    
    @staticmethod
    def _verify_admin(user_role: str):
        """Security: Enforces administrative boundaries."""
        if user_role != "admin":
            raise PermissionError("Access denied. OMP requires administrative privileges.")
            
    @staticmethod
    def get_full_platform_status(db: Session, user_role: str) -> Dict[str, Any]:
        """
        Returns a comprehensive snapshot of the entire enterprise platform.
        """
        ObservabilityAPI._verify_admin(user_role)
        
        return {
            "readiness_state": PlatformReadinessEngine.calculate_readiness(db),
            "health": EnterpriseHealthDashboard.get_platform_health(db),
            "metrics": LiveMetricsEngine.get_live_metrics(db),
            "active_alerts": OperationsConsole.get_active_alerts(db)
        }
        
    @staticmethod
    def get_diagnostic_report(db: Session, user_role: str, component: str) -> Dict[str, Any]:
        """
        Returns root cause analysis data for a specific component.
        """
        ObservabilityAPI._verify_admin(user_role)
        
        return {
            "component": component,
            "depends_on": EnterpriseDependencyMap.get_dependencies(component),
            "impacts": EnterpriseDependencyMap.calculate_impact(component)
        }
