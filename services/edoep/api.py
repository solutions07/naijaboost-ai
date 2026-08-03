from sqlalchemy.orm import Session
from typing import Dict, Any

from .orchestrator import EnterpriseExecutionOrchestrator
from .collaboration import HumanAICollaborationEngine
from .process_engine import EnterpriseProcessEngine
from .work_management import WorkManagementEngine
from .governance import ExecutionGovernance
from .resource_coordination import ResourceCoordinationEngine
from .cross_enterprise import CrossEnterpriseExecution
from .observability import ExecutionObservability
from .continuity import BusinessContinuityEngine
from .catalog import EnterpriseOperationsCatalog
from .eodc import EnterpriseOperationalDecisionCenter
from .eaee import EnterpriseAdaptiveExecutionEngine

class EDOEP_API:
    """
    EDOEP API
    RESTful boundary for the Enterprise Distributed Operations & Execution Platform.
    """
    
    @staticmethod
    def launch_governed_workflow(db: Session, workflow_name: str, initiator: str, initial_task_type: str) -> Dict[str, Any]:
        """
        Orchestrates the creation, task assignment, and audit logging of a new enterprise execution workflow.
        """
        # 1. Start Workflow
        w_id = EnterpriseExecutionOrchestrator.start_workflow(db, workflow_name, initiator)
        
        # 2. Assign Initial Task
        t_id = WorkManagementEngine.assign_task(db, w_id, initial_task_type, priority=100)
        
        # 3. Log Audit
        l_id = ExecutionGovernance.audit_action(db, w_id, f"Workflow initialized by {initiator}")
        
        return {
            "status": "WORKFLOW_LAUNCHED",
            "workflow_id": w_id,
            "initial_task_id": t_id,
            "audit_log_id": l_id
        }
