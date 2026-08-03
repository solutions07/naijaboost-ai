from typing import List, Dict, Any
from sqlalchemy.orm import Session
from models import SolutionTemplate

class EnterpriseSolutionCatalog:
    """
    EISF Module 10: Enterprise Solution Catalog
    The registry of all internal and external Industry Solutions available to the enterprise.
    """
    
    @staticmethod
    def list_certified_solutions(db: Session) -> List[Dict[str, Any]]:
        """Queries all templates that have passed governance certification."""
        templates = db.query(SolutionTemplate).filter_by(status="CERTIFIED").all()
        return [{"id": t.id, "name": t.name, "industry": t.target_industry} for t in templates]
