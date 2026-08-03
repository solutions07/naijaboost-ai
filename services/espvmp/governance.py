from sqlalchemy.orm import Session
from models import EnterpriseProject
import uuid

class ProjectGovernance:
    """
    ESPVMP Module 3: Program & Project Governance
    Manages the ledger of all active work and enforces stage gates.
    """
    
    @staticmethod
    def register_project(db: Session, portfolio_id: str, objective_id: str, name: str) -> str:
        """Registers a new initiative under a portfolio, aligned to a strategic objective."""
        proj_id = f"PROJ-{uuid.uuid4().hex[:8].upper()}"
        
        project = EnterpriseProject(
            id=proj_id,
            portfolio_id=portfolio_id,
            objective_id=objective_id,
            name=name,
            stage="IDEATION"
        )
        
        try:
            db.add(project)
            db.commit()
            return proj_id
        except Exception:
            db.rollback()
            raise
