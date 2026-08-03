import uuid
from sqlalchemy.orm import Session
from models import ReliabilityKnowledgeRecord

class ReliabilityKnowledgeBase:
    """
    EPRR Module 10: Reliability Knowledge Base
    Persists incident post-mortems and recovery procedures.
    """
    
    @staticmethod
    def log_incident(db: Session, incident_id: str, root_cause: str, impact: str, resolution: str, preventive_action: str, related_components: str, lessons_learned: str, recovery_procedure: str = None) -> str:
        """
        Logs a detailed post-mortem into the enterprise knowledge base.
        """
        kb_id = f"KB-{uuid.uuid4().hex[:10].upper()}"
        
        record = ReliabilityKnowledgeRecord(
            id=kb_id,
            incident_id=incident_id,
            root_cause=root_cause,
            impact=impact,
            resolution=resolution,
            preventive_action=preventive_action,
            related_components=related_components,
            recovery_procedure=recovery_procedure,
            lessons_learned=lessons_learned
        )
        
        try:
            db.add(record)
            db.commit()
            return kb_id
        except Exception:
            db.rollback()
            raise
