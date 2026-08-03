from sqlalchemy.orm import Session
from models import KnowledgeProvenance
import uuid

class EnterpriseKnowledgeProvenanceEngine:
    """
    EKIFP Module 11: Enterprise Knowledge Provenance Engine (EKPE)
    Maintains an unbroken chain of custody and source attribution for knowledge facts.
    """
    
    @staticmethod
    def log_provenance(db: Session, knowledge_id: str, citation: str, initial_confidence: float) -> str:
        """Records the specific origin and source confidence of a knowledge claim."""
        prov_id = f"PROV-{uuid.uuid4().hex[:8].upper()}"
        
        provenance = KnowledgeProvenance(
            id=prov_id,
            knowledge_id=knowledge_id,
            source_citation=citation,
            confidence_level=initial_confidence,
            verification_status="PENDING_VERIFICATION"
        )
        
        try:
            db.add(provenance)
            db.commit()
            return prov_id
        except Exception:
            db.rollback()
            raise
