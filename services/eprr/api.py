from typing import Dict, Any
from sqlalchemy.orm import Session
from .dashboard import EnterpriseReliabilityDashboard
from .chaos import EnterpriseChaosTestingFramework
from .disaster_recovery import DisasterRecoveryEngine
from .knowledge import ReliabilityKnowledgeBase

class EPRR_API:
    """
    EPRR API
    RESTful boundary for the Enterprise Platform Reliability & Resilience module.
    """
    
    @staticmethod
    def _verify_auth(user_role: str):
        if user_role not in ["executive", "administrator", "devops"]:
            raise PermissionError("EPRR Access denied.")
            
    @staticmethod
    def get_dashboard(db: Session, user_role: str) -> Dict[str, Any]:
        EPRR_API._verify_auth(user_role)
        return EnterpriseReliabilityDashboard.get_dashboard_data(db)
        
    @staticmethod
    def trigger_dr_backup(db: Session, user_role: str) -> str:
        if user_role not in ["executive", "administrator"]:
            raise PermissionError("Only Executives and Administrators can trigger DR Backups.")
        return DisasterRecoveryEngine.trigger_backup(db, user_role)
        
    @staticmethod
    def execute_chaos_test(db: Session, user_role: str, scenario: str, components: str, expected_behaviour: str) -> str:
        if user_role != "administrator":
            raise PermissionError("Only Administrators can trigger Chaos Tests.")
        return EnterpriseChaosTestingFramework.execute_test(db, user_role, scenario, components, expected_behaviour)
        
    @staticmethod
    def log_incident(db: Session, user_role: str, kb_data: dict) -> str:
        EPRR_API._verify_auth(user_role)
        return ReliabilityKnowledgeBase.log_incident(db, **kb_data)
