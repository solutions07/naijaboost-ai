from sqlalchemy.orm import Session
from models import KnowledgeVersion
import uuid
import hashlib

class KnowledgeVersioning:
    """
    EKIFP Module 4: Knowledge Versioning
    Maintains branch management and version history for factual changes.
    """
    
    @staticmethod
    def commit_revision(db: Session, knowledge_id: str, content: str, message: str) -> str:
        """Records a cryptographic hash of a new knowledge state."""
        v_id = f"KVER-{uuid.uuid4().hex[:8].upper()}"
        content_hash = hashlib.sha256(content.encode('utf-8')).hexdigest()
        
        version = KnowledgeVersion(
            id=v_id,
            knowledge_id=knowledge_id,
            version_hash=content_hash,
            commit_message=message
        )
        
        try:
            db.add(version)
            db.commit()
            return v_id
        except Exception:
            db.rollback()
            raise
