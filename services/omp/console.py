from typing import List, Dict, Any
from sqlalchemy.orm import Session
from models import RoutingDecisionRecord, ExecutionAudit, EnterpriseAlert

class OperationsConsole:
    """
    OMP Module 4: Operations Console
    Read-only interfaces for Administrative Diagnostics.
    """
    
    @staticmethod
    def get_routing_decisions(db: Session, limit: int = 50) -> List[Dict[str, Any]]:
        records = db.query(RoutingDecisionRecord).order_by(RoutingDecisionRecord.created_at.desc()).limit(limit).all()
        return [
            {
                "id": r.id,
                "campaign_id": r.campaign_id,
                "selected_provider": r.selected_provider,
                "failover_used": r.failover_used,
                "ai_used": r.ai_used,
                "decision_time_ms": r.decision_time_ms,
                "timestamp": r.created_at.isoformat()
            } for r in records
        ]
        
    @staticmethod
    def get_failover_history(db: Session, limit: int = 50) -> List[Dict[str, Any]]:
        records = db.query(RoutingDecisionRecord).filter(
            RoutingDecisionRecord.failover_used == "Yes"
        ).order_by(RoutingDecisionRecord.created_at.desc()).limit(limit).all()
        return [
            {
                "campaign_id": r.campaign_id,
                "alternative_providers": r.alternative_providers,
                "reason": r.decision_reason,
                "timestamp": r.created_at.isoformat()
            } for r in records
        ]
        
    @staticmethod
    def get_active_alerts(db: Session) -> List[Dict[str, Any]]:
        records = db.query(EnterpriseAlert).filter(
            EnterpriseAlert.acknowledged == False
        ).order_by(EnterpriseAlert.timestamp.desc()).all()
        return [
            {
                "id": r.id,
                "severity": r.severity,
                "source": r.source_component,
                "message": r.message,
                "timestamp": r.timestamp.isoformat()
            } for r in records
        ]
