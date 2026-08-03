from sqlalchemy.orm import Session
from models import KnowledgeRegistry

class KnowledgeGovernance:
    """
    EKIFP Module 3: Knowledge Governance
    Enforces expiration, access controls, and retention rules.
    """
    
    @staticmethod
    def archive_stale_knowledge(db: Session, knowledge_id: str) -> bool:
        """Archives knowledge assets that fail freshness or policy retention checks."""
        asset = db.query(KnowledgeRegistry).filter_by(id=knowledge_id).first()
        if asset and asset.status != "ARCHIVED":
            asset.status = "ARCHIVED"
            db.commit()
            return True
        return False
