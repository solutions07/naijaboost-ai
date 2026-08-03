from sqlalchemy.orm import Session
from .dashboard import EnterpriseHealthDashboard
from .console import OperationsConsole

class PlatformReadinessEngine:
    """
    OMP Module 7: Platform Readiness Engine
    Calculates the overall state of the Enterprise Platform (Operational, Degraded, Maintenance, Critical).
    """
    
    @staticmethod
    def calculate_readiness(db: Session) -> str:
        """
        Determines readiness based on component health and unacknowledged alerts.
        """
        health = EnterpriseHealthDashboard.get_platform_health(db)
        alerts = OperationsConsole.get_active_alerts(db)
        
        # 1. Check for Critical Alerts
        critical_alerts = [a for a in alerts if a["severity"] == "CRITICAL"]
        if len(critical_alerts) > 0:
            return "CRITICAL"
            
        # 2. Check for Offline Components
        offline_comps = [name for name, data in health.items() if data["status"] == "OFFLINE"]
        if len(offline_comps) > 0:
            # If Campaign Engine, Wallet, or Bus are offline, it's critical. 
            # Otherwise, just degraded.
            core_systems = ["Campaign Engine", "Wallet Engine", "Enterprise Message Bus"]
            for core in core_systems:
                if core in offline_comps:
                    return "CRITICAL"
            return "DEGRADED"
            
        # 3. Check for Degraded Components or Warning Alerts
        warning_alerts = [a for a in alerts if a["severity"] == "WARNING"]
        degraded_comps = [name for name, data in health.items() if data["status"] == "DEGRADED"]
        
        if len(warning_alerts) > 0 or len(degraded_comps) > 0:
            return "DEGRADED"
            
        return "OPERATIONAL"
