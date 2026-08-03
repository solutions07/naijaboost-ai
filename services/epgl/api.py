from typing import Dict, Any
from sqlalchemy.orm import Session
from .dashboard import GovernanceDashboard
from .configuration import EnterpriseConfigurationManagement
from .features import EnterpriseFeatureManagement
from .release import ReleaseDeploymentGovernance
from .compliance import ComplianceAuditEngine
from .ecas import EnterpriseChangeAdvisorySystem
from .standards import StandardsQualityRegistry
from .policy import EnterprisePolicyEngine
from .lifecycle import PlatformLifecycleManagement

class EPGL_API:
    """
    EPGL API
    RESTful boundary for the Enterprise Platform Governance & Lifecycle module.
    """
    
    @staticmethod
    def _verify_auth(user_role: str, action: str):
        if user_role not in ["executive", "administrator"]:
            raise PermissionError(f"EPGL Access denied for action: {action}. Requires Administrator.")
            
    @staticmethod
    def get_governance_dashboard(db: Session, user_role: str) -> Dict[str, Any]:
        EPGL_API._verify_auth(user_role, "view_dashboard")
        return GovernanceDashboard.get_dashboard_data(db)
        
    @staticmethod
    def submit_ecas_request(db: Session, user_role: str, cr_data: Dict[str, Any]) -> str:
        # Standard users can submit, but only admins can approve
        return EnterpriseChangeAdvisorySystem.submit_change_request(db, cr_data)
        
    @staticmethod
    def approve_release(db: Session, user_role: str, release_id: str) -> bool:
        EPGL_API._verify_auth(user_role, "approve_release")
        
        # Pass to Policy Engine first
        metadata = {"approved_by": user_role, "rollback_version": "v1.0.0"} # Mock metadata
        EnterprisePolicyEngine.evaluate_release_policy(metadata)
        
        # Log to Immutable Audit
        ComplianceAuditEngine.log_action(db, "RELEASE_APPROVAL", release_id, user_role)
        
        return ReleaseDeploymentGovernance.approve_release(db, release_id, user_role)
        
    @staticmethod
    def flip_feature_flag(db: Session, user_role: str, feature_name: str, is_enabled: bool) -> str:
        EPGL_API._verify_auth(user_role, "flip_feature_flag")
        
        # Log to Immutable Audit
        ComplianceAuditEngine.log_action(db, "FEATURE_FLAG_FLIP", feature_name, user_role, {"is_enabled": is_enabled})
        
        return EnterpriseFeatureManagement.set_feature_flag(db, feature_name, is_enabled, user_role)
