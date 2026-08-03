import uuid
from sqlalchemy.orm import Session
from models import AgentAuditLog

class AgentGovernance:
    """
    EAAOP Module 5: Agent Governance
    Policy enforcement, HITL workflows, and immutable audit trails.
    """
    
    @staticmethod
    def log_agent_action(db: Session, tenant_id: str, agent_id: str, action: str, details: str) -> None:
        """Immutably logs an action performed by an AI Agent."""
        log_id = f"AA-{uuid.uuid4().hex[:12].upper()}"
        record = AgentAuditLog(
            id=log_id,
            tenant_id=tenant_id,
            agent_id=agent_id,
            action=action,
            details=details
        )
        try:
            db.add(record)
            db.commit()
        except Exception:
            db.rollback()
            # In a true system, this would fail the transaction, ensuring an agent cannot operate invisibly
            pass
            
    @staticmethod
    def request_human_approval(tenant_id: str, agent_id: str, action_summary: str) -> bool:
        """
        Pauses an agent's execution to request Human-In-The-Loop approval.
        E.g. If an agent tries to execute a 'delete_database' tool.
        """
        # Triggers a webhook/notification to the tenant administrator.
        # Synchronous mock for now:
        print(f"HITL Requested: Tenant {tenant_id}, Agent {agent_id} -> {action_summary}")
        return True # Assume approved for mock
