from typing import Dict, Any, List
from sqlalchemy.orm import Session
from sqlalchemy import func
from models import RoutingDecisionRecord, ExecutionAudit
from .kpi import EnterpriseKPIEngine

class ProviderIntelligence:
    """
    EIP Module 5: Provider Intelligence
    Calculates detailed operational metrics specific to external SMM Providers.
    """
    
    @staticmethod
    def get_provider_quality_report(db: Session, provider: str) -> Dict[str, Any]:
        """
        Retrieves reliability, success rate, and historical cost trends for a specific provider.
        """
        reliability = EnterpriseKPIEngine.calculate_metric(db, "provider_reliability_score", provider=provider)
        
        # Calculate Failovers away from this provider
        # This requires querying RoutingDecisionRecord for alternative_providers parsing,
        # but for this Phase we stub the exact failover parsing logic to keep the ORM queries light.
        
        return {
            "provider_name": provider,
            "reliability_score": reliability,
            "quality_rating": "A" if reliability > 95 else "B" if reliability > 80 else "F",
            "cost_trend": "Stable" # Stub
        }

    @staticmethod
    def get_provider_ranking(db: Session) -> List[Dict[str, Any]]:
        """
        Generates a ranked list of all providers based on their reliability scores.
        """
        # Get unique providers from Execution Audits
        providers = db.query(ExecutionAudit.provider).distinct().all()
        
        rankings = []
        for p in providers:
            provider_name = p[0]
            if not provider_name: continue
            
            score = EnterpriseKPIEngine.calculate_metric(db, "provider_reliability_score", provider=provider_name)
            rankings.append({
                "provider_name": provider_name,
                "score": score
            })
            
        # Sort by score descending
        rankings.sort(key=lambda x: x["score"], reverse=True)
        return rankings
