from sqlalchemy.orm import Session
from sqlalchemy import func
from models import Campaign, ExecutionAudit, RoutingDecisionRecord
from datetime import datetime, timedelta

class LogicalIntelligenceWarehouse:
    """
    EIP Module 1: Enterprise Intelligence Warehouse
    Read-only, optimized aggregation queries over existing transactional schemas.
    """
    
    @staticmethod
    def _get_date_threshold(days: int) -> datetime:
        return datetime.utcnow() - timedelta(days=days)
    
    @staticmethod
    def get_revenue(db: Session, days: int = 30) -> float:
        """Calculates revenue from completed campaigns."""
        threshold = LogicalIntelligenceWarehouse._get_date_threshold(days)
        # Using Campaigns price as a proxy for revenue
        rev = db.query(func.sum(Campaign.price)).filter(
            Campaign.status == "Completed",
            Campaign.created_at >= threshold
        ).scalar()
        return rev or 0.0

    @staticmethod
    def get_cost(db: Session, days: int = 30) -> float:
        """Calculates cost of goods sold from execution audits."""
        threshold = LogicalIntelligenceWarehouse._get_date_threshold(days)
        # For our architecture, reserved_amount in execution audits is the proxy for provider cost
        cost = db.query(func.sum(ExecutionAudit.reserved_amount)).filter(
            ExecutionAudit.result_status == "COMPLETED",
            ExecutionAudit.created_at >= threshold
        ).scalar()
        return cost or 0.0
        
    @staticmethod
    def get_success_rate(db: Session, days: int = 30) -> float:
        threshold = LogicalIntelligenceWarehouse._get_date_threshold(days)
        total = db.query(func.count(Campaign.id)).filter(Campaign.created_at >= threshold).scalar() or 0
        if total == 0: return 0.0
        completed = db.query(func.count(Campaign.id)).filter(
            Campaign.status == "Completed",
            Campaign.created_at >= threshold
        ).scalar() or 0
        return round((completed / total) * 100, 2)
        
    @staticmethod
    def get_provider_reliability(db: Session, provider: str, days: int = 30) -> float:
        """
        Placeholder logic for calculating reliability from ExecutionAudits and Routing Decisions.
        Returns a score from 0-100.
        """
        threshold = LogicalIntelligenceWarehouse._get_date_threshold(days)
        total_attempts = db.query(func.count(ExecutionAudit.id)).filter(
            ExecutionAudit.provider == provider,
            ExecutionAudit.created_at >= threshold
        ).scalar() or 0
        
        if total_attempts == 0: return 100.0
        
        successful_attempts = db.query(func.count(ExecutionAudit.id)).filter(
            ExecutionAudit.provider == provider,
            ExecutionAudit.result_status == "COMPLETED",
            ExecutionAudit.created_at >= threshold
        ).scalar() or 0
        
        return round((successful_attempts / total_attempts) * 100, 2)
