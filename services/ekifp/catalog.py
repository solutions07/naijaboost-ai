from sqlalchemy.orm import Session
from models import KnowledgeRegistry
from typing import List, Dict, Any

class EnterpriseKnowledgeCatalog:
    """
    EKIFP Module 10: Enterprise Knowledge Catalog
    The centralized index and taxonomy for discovering internal and external knowledge.
    """
    
    @staticmethod
    def query_catalog(db: Session, classification_level: str) -> List[Dict[str, Any]]:
        """Queries the catalog, enforcing classification boundaries."""
        results = db.query(KnowledgeRegistry).filter_by(classification=classification_level, status="PUBLISHED").all()
        return [{"id": k.id, "title": k.title, "owner": k.owner_org_id} for k in results]
