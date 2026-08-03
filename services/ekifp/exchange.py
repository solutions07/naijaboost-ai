from sqlalchemy.orm import Session
from models import KnowledgeExchangeContract
import uuid

class KnowledgeExchangeFramework:
    """
    EKIFP Module 9: Knowledge Exchange Framework
    Securely synchronizes and validates shared datasets across the federation.
    """
    
    @staticmethod
    def register_exchange_contract(db: Session, provider_id: str, consumer_id: str, domain: str) -> str:
        """Establishes the sharing boundary for specific knowledge domains."""
        c_id = f"KEXC-{uuid.uuid4().hex[:8].upper()}"
        
        contract = KnowledgeExchangeContract(
            id=c_id,
            provider_org_id=provider_id,
            consumer_org_id=consumer_id,
            knowledge_domain=domain
        )
        
        try:
            db.add(contract)
            db.commit()
            return c_id
        except Exception:
            db.rollback()
            raise
