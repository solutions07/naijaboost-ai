from sqlalchemy.orm import Session
from models import SolutionTemplate
import uuid

class SolutionTemplateFramework:
    """
    EISF Module 1: Solution Template Framework
    Defines the baseline structure for packaging enterprise solutions.
    """
    
    @staticmethod
    def create_template(db: Session, name: str, target_industry: str, base_version: str) -> str:
        """Registers a new Industry Solution Template."""
        template_id = f"TMPL-{uuid.uuid4().hex[:8].upper()}"
        
        tmpl = SolutionTemplate(
            id=template_id,
            name=name,
            target_industry=target_industry,
            base_version=base_version
        )
        
        try:
            db.add(tmpl)
            db.commit()
            return template_id
        except Exception:
            db.rollback()
            raise
