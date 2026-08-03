from typing import List, Dict, Any
from sqlalchemy.orm import Session
from models import AgentRecord

class AgentMarketplace:
    """
    EAAOP Module 9: Agent Marketplace
    Discovery of Internal and 3rd Party Agents.
    """
    
    @staticmethod
    def get_marketplace_agents(db: Session, trust_level: str = None) -> List[Dict[str, Any]]:
        """Queries agents available for deployment to a tenant."""
        query = db.query(AgentRecord).filter_by(status="ACTIVE")
        # In reality, this would join with EEMP to filter by trust tier
        return [{"id": a.id, "name": a.name, "version": a.current_version} for a in query.all()]
