from typing import Dict, Any

class MetricCatalog:
    """
    EIP Module 10: Metric Catalog
    Defines the standard definitions for all enterprise KPIs.
    Serves as the governance and metadata dictionary for AI reasoning.
    """
    
    CATALOG = {
        "revenue_30d": {
            "name": "30-Day Gross Revenue",
            "description": "Total amount charged to customers in the last 30 days.",
            "formula": "SUM(Campaign.price) WHERE status='Completed' AND created_at >= NOW() - 30d",
            "owner": "Finance Team",
            "access_level": "Executive"
        },
        "gross_margin_pct": {
            "name": "Gross Margin Percentage",
            "description": "Percentage of revenue remaining after provider costs.",
            "formula": "((Revenue - ProviderCost) / Revenue) * 100",
            "owner": "Finance Team",
            "access_level": "Executive"
        },
        "campaign_success_rate": {
            "name": "Campaign Success Rate",
            "description": "Percentage of campaigns that successfully complete.",
            "formula": "(Completed / Total) * 100",
            "owner": "Operations Team",
            "access_level": "Analyst"
        },
        "provider_reliability_score": {
            "name": "Provider Reliability Score",
            "description": "A composite score (0-100) factoring in success rate, latency, and failovers.",
            "formula": "(SuccessRate * 0.7) + (SpeedScore * 0.3)",
            "owner": "Engineering Team",
            "access_level": "Analyst"
        }
    }
    
    @staticmethod
    def get_metric_definition(metric_id: str) -> Dict[str, Any]:
        if metric_id not in MetricCatalog.CATALOG:
            raise ValueError(f"Metric {metric_id} not found in catalog.")
        return MetricCatalog.CATALOG[metric_id]
        
    @staticmethod
    def get_all_metrics() -> Dict[str, Dict[str, Any]]:
        return MetricCatalog.CATALOG
