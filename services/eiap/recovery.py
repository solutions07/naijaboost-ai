from sqlalchemy.orm import Session
from models import WorkflowRecord

class WorkflowRecoveryEngine:
    """
    EIAP Module 10: Workflow Recovery Engine
    Handles retry policies, Dead-Letter queues, and manual restarts without blocking transactional workflows.
    """
    
    @staticmethod
    def handle_failure(db: Session, workflow_id: str, error_msg: str) -> None:
        """
        Marks a workflow for retry or sends it to a dead-letter queue.
        """
        record = db.query(WorkflowRecord).filter(WorkflowRecord.id == workflow_id).first()
        if not record:
            return
            
        record.retry_count += 1
        record.error_message = error_msg
        
        if record.retry_count < 3:
            record.status = "RETRYING"
            # In a real system, this would schedule a delayed job in Celery/RabbitMQ
        else:
            record.status = "FAILED"
            # Dead-lettered
            
        try:
            db.commit()
        except Exception:
            db.rollback()
            raise
            
    @staticmethod
    def manual_resume(db: Session, workflow_id: str) -> str:
        """
        Allows an administrator to manually resume a dead-lettered workflow.
        """
        record = db.query(WorkflowRecord).filter(WorkflowRecord.id == workflow_id).first()
        if not record or record.status != "FAILED":
            raise ValueError(f"Cannot resume workflow {workflow_id}. Current status: {record.status if record else 'NOT FOUND'}")
            
        record.status = "PENDING"
        record.retry_count = 0
        db.commit()
        
        # In a real system, publish a resume event to the Message Bus here
        return f"Workflow {workflow_id} marked for manual resume."
