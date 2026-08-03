from sqlalchemy.orm import Session
from models import KnowledgeRegistry
import uuid

class FederatedKnowledgeRegistry:
    """
    EKIFP Module 1: Federated Knowledge Registry
    Core ledger for all shared enterprise knowledge assets.
    """
    
    @staticmethod
    def register_knowledge(db: Session, title: str, owner_org_id: str, classification: str) -> str:
        """Registers a new knowledge asset into the enterprise ledger."""
        k_id = f"KNOW-{uuid.uuid4().hex[:8].upper()}"
        
        asset = KnowledgeRegistry(
            id=k_id,
            title=title,
            owner_org_id=owner_org_id,
            classification=classification,
            status="DRAFT"
        )
        
        try:
            db.add(asset)
            db.commit()
            return k_id
        except Exception:
            db.rollback()
            raise
