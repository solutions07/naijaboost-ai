from typing import Dict, Any, List
from sqlalchemy.orm import Session
from .automation import WorkflowAutomationEngine
from .recovery import WorkflowRecoveryEngine
from .observability import IntegrationObservability
from .catalog import IntegrationCatalog
from .registry import EnterpriseConnectorRegistry
from .governance import IntegrationGovernance

class AutomationAPI:
    """
    EIAP Module 8: Automation API
    RESTful boundary for the Enterprise Integration & Automation Platform.
    """
    
    @staticmethod
    def _verify_auth(user_role: str):
        if not IntegrationGovernance.verify_automation_rbac(user_role):
            raise PermissionError("EIAP Access denied. Requires executive or administrator role.")
            
    @staticmethod
    def trigger_workflow(db: Session, user_role: str, name: str, payload: dict) -> str:
        """Manually triggers a workflow from the UI."""
        AutomationAPI._verify_auth(user_role)
        return WorkflowAutomationEngine.trigger_workflow(db, name, "MANUAL", payload)
        
    @staticmethod
    def resume_workflow(db: Session, user_role: str, workflow_id: str) -> str:
        """Manually resumes a dead-lettered workflow."""
        AutomationAPI._verify_auth(user_role)
        return WorkflowRecoveryEngine.manual_resume(db, workflow_id)
        
    @staticmethod
    def get_catalog(user_role: str) -> Dict[str, Any]:
        """Returns the static integration metadata catalog."""
        AutomationAPI._verify_auth(user_role)
        return IntegrationCatalog.get_catalog()
        
    @staticmethod
    def get_runtime_registry(db: Session, user_role: str) -> List[Dict[str, Any]]:
        """Returns the dynamic connector registry status."""
        AutomationAPI._verify_auth(user_role)
        return EnterpriseConnectorRegistry.list_connectors(db)
        
    @staticmethod
    def get_metrics(db: Session, user_role: str) -> Dict[str, Any]:
        """Returns observability metrics for the Integration layer."""
        AutomationAPI._verify_auth(user_role)
        return IntegrationObservability.get_metrics(db)
