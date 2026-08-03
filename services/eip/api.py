from typing import Dict, Any, List
from sqlalchemy.orm import Session
from .executive import ExecutiveDashboard
from .bi import BusinessIntelligence
from .providers import ProviderIntelligence
from .customers import CustomerIntelligence
from .reporting import EnterpriseReporting
from .forecasting import PredictiveAnalytics
from .kpi import EnterpriseKPIEngine
from .catalog import MetricCatalog

class IntelligenceAPI:
    """
    EIP Module 8: Intelligence API
    Provides strict Role-Based Access Control (RBAC) to the EIP Engines.
    """
    
    @staticmethod
    def _verify_role(user_role: str, allowed_roles: List[str]):
        """Enforces RBAC on Intelligence APIs."""
        if user_role not in allowed_roles:
            raise PermissionError(f"Access denied. Requires one of {allowed_roles}.")
            
    @staticmethod
    def get_executive_dashboard(db: Session, user_role: str) -> Dict[str, Any]:
        IntelligenceAPI._verify_role(user_role, ["executive"])
        return ExecutiveDashboard.get_executive_summary(db)
        
    @staticmethod
    def get_business_intelligence(db: Session, user_role: str, days: int = 30) -> Dict[str, Any]:
        IntelligenceAPI._verify_role(user_role, ["executive", "analyst"])
        return {
            "financials": BusinessIntelligence.get_financial_kpis(db, days),
            "operations": BusinessIntelligence.get_operational_kpis(db)
        }
        
    @staticmethod
    def get_provider_intelligence(db: Session, user_role: str) -> Dict[str, Any]:
        IntelligenceAPI._verify_role(user_role, ["executive", "analyst"])
        return {
            "rankings": ProviderIntelligence.get_provider_ranking(db)
        }
        
    @staticmethod
    def get_customer_intelligence(db: Session, user_role: str, user_id: str) -> Dict[str, Any]:
        IntelligenceAPI._verify_role(user_role, ["executive", "analyst"])
        return CustomerIntelligence.get_customer_summary(db, user_id)
        
    @staticmethod
    def generate_report(db: Session, user_role: str, interval: str) -> Dict[str, Any]:
        IntelligenceAPI._verify_role(user_role, ["executive", "analyst"])
        return EnterpriseReporting.generate_report(db, interval)
        
    @staticmethod
    def get_metric_catalog(user_role: str) -> Dict[str, Any]:
        IntelligenceAPI._verify_role(user_role, ["executive", "analyst", "admin"])
        return MetricCatalog.get_all_metrics()
        
    @staticmethod
    def get_forecast(user_role: str, forecast_type: str) -> Dict[str, Any]:
        IntelligenceAPI._verify_role(user_role, ["executive", "analyst"])
        if forecast_type == "demand":
            return PredictiveAnalytics.forecast_demand(days_ahead=30)
        elif forecast_type == "revenue":
            return PredictiveAnalytics.forecast_revenue(months_ahead=3)
        else:
            raise ValueError(f"Unknown forecast type: {forecast_type}")
