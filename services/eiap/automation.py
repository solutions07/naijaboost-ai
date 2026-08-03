import uuid
from typing import Dict, Any
from sqlalchemy.orm import Session
from models import WorkflowRecord
from .hub import EnterpriseIntegrationHub
from .recovery import WorkflowRecoveryEngine

class WorkflowAutomationEngine:
    """
    EIAP Module 2: Workflow Automation Engine
    Executes event-driven, scheduled, or manual workflows asynchronously.
    """
    
    @staticmethod
    def trigger_workflow(db: Session, name: str, trigger_type: str, payload: dict) -> str:
        """
        Initializes a workflow execution record.
        """
        workflow_id = f"WF-{uuid.uuid4().hex[:10].upper()}"
        
        record = WorkflowRecord(
            id=workflow_id,
            name=name,
            trigger_type=trigger_type.upper(),
            payload=payload,
            status="RUNNING"
        )
        
        try:
            db.add(record)
            db.commit()
            
            # Execute workflow steps synchronously for now, though architecture dictates async (e.g. Celery)
            WorkflowAutomationEngine._execute_steps(db, record)
            return workflow_id
            
        except Exception as e:
            db.rollback()
            # If execution fails, push to Recovery Engine (Module 10)
            WorkflowRecoveryEngine.handle_failure(db, workflow_id, str(e))
            raise e

    @staticmethod
    def _execute_steps(db: Session, record: WorkflowRecord) -> None:
        """
        Iterates through workflow steps. Simulates dispatching to external connectors.
        """
        try:
            # Simulated steps based on payload
            if record.name == "SyncNewCustomer":
                EnterpriseIntegrationHub.dispatch_to_connector("SFDC-01", record.payload)
                
            record.status = "COMPLETED"
            db.commit()
        except Exception as e:
            record.status = "FAILED"
            record.error_message = str(e)
            db.commit()
            raise
