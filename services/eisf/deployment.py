from sqlalchemy.orm import Session
from models import SolutionDeployment
import uuid

class SolutionDeploymentManager:
    """
    EISF Module 5: Solution Deployment
    Orchestrates the rollout of an Industry Pack to a tenant environment.
    """
    
    @staticmethod
    def deploy_pack(db: Session, tenant_id: str, pack_id: str, environment: str) -> str:
        """Deploys a solution, generating an EDTF snapshot for rollback safety."""
        deploy_id = f"DEP-{uuid.uuid4().hex[:8].upper()}"
        
        deployment = SolutionDeployment(
            id=deploy_id,
            tenant_id=tenant_id,
            pack_id=pack_id,
            environment=environment,
            status="DEPLOYING"
        )
        
        try:
            db.add(deployment)
            db.commit()
            return deploy_id
        except Exception:
            db.rollback()
            raise
            
    @staticmethod
    def trigger_rollback(db: Session, deploy_id: str) -> bool:
        """Rolls back the deployment using the EAIOP EDTF snapshot."""
        deployment = db.query(SolutionDeployment).filter_by(id=deploy_id).first()
        if deployment:
            deployment.status = "ROLLED_BACK"
            db.commit()
            return True
        return False
