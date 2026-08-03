from typing import Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import func
from models import Campaign

class CustomerIntelligence:
    """
    EIP Module 6: Customer Intelligence
    Provides macro-level aggregations on customer behaviors (LTV, Retention).
    """
    
    @staticmethod
    def get_customer_summary(db: Session, user_id: str) -> Dict[str, Any]:
        """
        Calculates Lifetime Value (LTV) and basic behavioral risk indicators.
        """
        # Lifetime Value (Total money spent)
        ltv = db.query(func.sum(Campaign.price)).filter(
            Campaign.user_id == user_id,
            Campaign.status == "Completed"
        ).scalar() or 0.0
        
        # Order Count
        order_count = db.query(func.count(Campaign.id)).filter(
            Campaign.user_id == user_id
        ).scalar() or 0
        
        # Simple risk heuristic: High volume of failed/refunded orders?
        failed_count = db.query(func.count(Campaign.id)).filter(
            Campaign.user_id == user_id,
            Campaign.status == "Failed"
        ).scalar() or 0
        
        risk = "LOW"
        if order_count > 0:
            fail_rate = failed_count / order_count
            if fail_rate > 0.3:
                risk = "HIGH"
            elif fail_rate > 0.1:
                risk = "MEDIUM"
                
        return {
            "user_id": user_id,
            "lifetime_value": round(ltv, 2),
            "total_orders": order_count,
            "failed_orders": failed_count,
            "risk_indicator": risk,
            "retention_status": "ACTIVE" if order_count > 0 else "INACTIVE"
        }
