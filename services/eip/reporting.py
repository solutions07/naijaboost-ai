from typing import Dict, Any, List
from sqlalchemy.orm import Session
from .bi import BusinessIntelligence

class EnterpriseReporting:
    """
    EIP Module 7: Enterprise Reporting
    Orchestrates the generation of Daily, Weekly, Monthly, Quarterly, and Annual reports.
    Prepares payloads for future export extensions (PDF, Excel, CSV).
    """
    
    @staticmethod
    def generate_report(db: Session, interval: str) -> Dict[str, Any]:
        """
        Generates a standardized JSON report payload based on the requested interval.
        Valid intervals: 'daily', 'weekly', 'monthly', 'quarterly', 'annual'.
        """
        days_map = {
            "daily": 1,
            "weekly": 7,
            "monthly": 30,
            "quarterly": 90,
            "annual": 365
        }
        
        days = days_map.get(interval.lower(), 30)
        
        financials = BusinessIntelligence.get_financial_kpis(db, days=days)
        ops = BusinessIntelligence.get_operational_kpis(db) # In a full system, Ops KPI would accept days too
        
        return {
            "report_type": "Enterprise Summary",
            "interval": interval.upper(),
            "days_covered": days,
            "data": {
                "financials": financials,
                "operations": ops
            },
            "export_formats_available": ["JSON", "PDF (Stub)", "CSV (Stub)", "Excel (Stub)"]
        }
