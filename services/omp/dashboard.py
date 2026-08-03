import logging
from typing import Dict, Any
from sqlalchemy.orm import Session
from models import HealthSnapshot

logger = logging.getLogger(__name__)

class EnterpriseHealthDashboard:
    """
    OMP Module 1: Enterprise Health Dashboard
    Aggregates the operational status for all core subsystems.
    """
    
    @staticmethod
    def get_platform_health(db: Session) -> Dict[str, Any]:
        """
        Retrieves the latest health snapshots for all enterprise components.
        """
        components = [
            "Campaign Engine", "Wallet Engine", "Authentication",
            "Provider Abstraction Layer (PAL)", "Enterprise Event Gateway (EEG)",
            "Enterprise Intelligent Provider Router (EIPR)", "Enterprise Message Bus",
            "Enterprise Experience Platform (EXP)"
        ]
        
        health_data = {}
        for comp in components:
            # Get latest snapshot
            snapshot = db.query(HealthSnapshot).filter(
                HealthSnapshot.component_name == comp
            ).order_by(HealthSnapshot.timestamp.desc()).first()
            
            if snapshot:
                health_data[comp] = {
                    "status": snapshot.status,
                    "last_check": snapshot.timestamp.isoformat(),
                    "error_count": snapshot.error_count,
                    "latency_ms": snapshot.latency_ms,
                    "throughput": snapshot.throughput
                }
            else:
                health_data[comp] = {
                    "status": "UNKNOWN",
                    "last_check": None,
                    "error_count": 0,
                    "latency_ms": 0.0,
                    "throughput": 0.0
                }
                
        return health_data
