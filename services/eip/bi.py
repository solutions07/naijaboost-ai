from typing import Dict, Any
from sqlalchemy.orm import Session
from .kpi import EnterpriseKPIEngine

class BusinessIntelligence:
    """
    EIP Module 2: Business Intelligence
    Exposes explicit operational KPIs.
    """
    
    @staticmethod
    def get_financial_kpis(db: Session, days: int = 30) -> Dict[str, Any]:
        """
        Retrieves Revenue, Cost, and Margin.
        """
        rev = EnterpriseKPIEngine.calculate_metric(db, "revenue_30d")
        margin = EnterpriseKPIEngine.calculate_metric(db, "gross_margin_pct")
        
        return {
            "interval_days": days,
            "revenue": rev,
            "gross_margin_percentage": margin
        }
        
    @staticmethod
    def get_operational_kpis(db: Session) -> Dict[str, Any]:
        """
        Retrieves top level operational success metrics.
        """
        return {
            "campaign_success_rate": EnterpriseKPIEngine.calculate_metric(db, "campaign_success_rate")
        }
