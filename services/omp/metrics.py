from typing import Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import func
from models import Campaign, RoutingDecisionRecord, ExecutionAudit, ActivityTimelineRecord

class LiveMetricsEngine:
    """
    OMP Module 2: Live Metrics Engine
    Calculates realtime statistics securely from Database telemetry.
    """
    
    @staticmethod
    def get_live_metrics(db: Session) -> Dict[str, Any]:
        """
        Calculates and returns the core enterprise metrics.
        """
        total_orders = db.query(func.count(Campaign.id)).scalar() or 0
        successful = db.query(func.count(Campaign.id)).filter(Campaign.status == "Completed").scalar() or 0
        failed = db.query(func.count(Campaign.id)).filter(Campaign.status == "Failed").scalar() or 0
        
        success_rate = (successful / total_orders * 100) if total_orders > 0 else 0.0
        failure_rate = (failed / total_orders * 100) if total_orders > 0 else 0.0
        
        avg_routing_time = db.query(func.avg(RoutingDecisionRecord.decision_time_ms)).scalar() or 0.0
        failover_count = db.query(func.count(RoutingDecisionRecord.id)).filter(RoutingDecisionRecord.failover_used == "Yes").scalar() or 0
        ai_usage_count = db.query(func.count(RoutingDecisionRecord.id)).filter(RoutingDecisionRecord.ai_used == "Yes").scalar() or 0
        
        avg_provider_time = db.query(func.avg(ExecutionAudit.execution_time_ms)).scalar() or 0.0
        
        # Simplified metrics for OMP dashboard
        return {
            "orders_processed": total_orders,
            "campaign_success_rate_percent": round(success_rate, 2),
            "campaign_failure_rate_percent": round(failure_rate, 2),
            "average_routing_time_ms": round(avg_routing_time, 2),
            "average_provider_response_time_ms": round(avg_provider_time, 2),
            "failover_count": failover_count,
            "ai_tie_break_usage": ai_usage_count
        }
