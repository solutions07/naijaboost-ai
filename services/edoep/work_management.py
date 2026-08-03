from sqlalchemy.orm import Session
from models import ExecutionTask
import uuid

class WorkManagementEngine:
    """
    EDOEP Module 4: Work Management Engine
    Manages priority queuing, capacity planning, and dynamic task assignment between humans and AI.
    """
    
    @staticmethod
    def assign_task(db: Session, workflow_id: str, task_type: str, priority: int) -> str:
        """Queues a new task with assigned priority."""
        t_id = f"TASK-{uuid.uuid4().hex[:8].upper()}"
        
        task = ExecutionTask(
            id=t_id,
            workflow_id=workflow_id,
            task_type=task_type,
            status="QUEUED",
            priority=priority
        )
        
        try:
            db.add(task)
            db.commit()
            return t_id
        except Exception:
            db.rollback()
            raise
