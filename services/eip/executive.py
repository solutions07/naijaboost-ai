from typing import Dict, Any
from sqlalchemy.orm import Session
from .bi import BusinessIntelligence
# Need OMP Readiness
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from services.omp.readiness import PlatformReadinessEngine

class ExecutiveDashboard:
    """
    EIP Module 3: Executive Dashboard
    Provides a comprehensive, high-level JSON snapshot for the CEO morning-briefing UI.
    """
    
    @staticmethod
    def get_executive_summary(db: Session) -> Dict[str, Any]:
        """
        Rolls up financials, platform readiness, and top level KPI into one payload.
        """
        financials = BusinessIntelligence.get_financial_kpis(db)
        ops = BusinessIntelligence.get_operational_kpis(db)
        readiness = PlatformReadinessEngine.calculate_readiness(db)
        
        return {
            "platform_readiness_state": readiness,
            "financials": financials,
            "operations": ops,
            "growth": {
                "active_customers_30d": "To Be Implemented", # Placeholder
            },
            "provider_health": {
                "top_performing_provider": "JAP", # Placeholder for ranking
                "critical_provider_alerts": 0
            }
        }
