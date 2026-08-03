from sqlalchemy.orm import Session
from models import Portfolio
import uuid

class PortfolioManagement:
    """
    ESPVMP Module 2: Portfolio Management
    Groups initiatives into governed investment buckets.
    """
    
    @staticmethod
    def create_portfolio(db: Session, name: str, budget: float) -> str:
        """Registers a new strategic portfolio with an initial budget allocation."""
        p_id = f"PORT-{uuid.uuid4().hex[:8].upper()}"
        
        portfolio = Portfolio(
            id=p_id,
            name=name,
            budget_allocated=budget,
            health_score=100.0
        )
        
        try:
            db.add(portfolio)
            db.commit()
            return p_id
        except Exception:
            db.rollback()
            raise
