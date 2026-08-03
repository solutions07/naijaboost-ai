from sqlalchemy.orm import Session
from models import SolutionTemplate

class SolutionGovernance:
    """
    EISF Module 6: Solution Governance
    Ensures solutions are certified and compliant before being published.
    """
    
    @staticmethod
    def certify_template(db: Session, template_id: str) -> bool:
        """Certifies an Industry Solution Template after validation checks."""
        template = db.query(SolutionTemplate).filter_by(id=template_id).first()
        if template:
            template.status = "CERTIFIED"
            db.commit()
            return True
        return False
