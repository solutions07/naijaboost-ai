import uuid
import json
from typing import Dict, Any
from sqlalchemy.orm import Session
from models import AgentMemory

class AgentMemoryContext:
    """
    EAAOP Module 4: Agent Memory & Context Management
    Strict tenant isolation for ephemeral and long-term agent memory.
    """
    
    @staticmethod
    def save_session_context(db: Session, tenant_id: str, agent_id: str, session_id: str, context_data: Dict[str, Any]) -> bool:
        """Persists short-term conversation/workflow memory."""
        record = db.query(AgentMemory).filter_by(
            tenant_id=tenant_id, agent_id=agent_id, session_id=session_id
        ).first()
        
        if not record:
            record = AgentMemory(
                id=f"MEM-{uuid.uuid4().hex[:8]}",
                tenant_id=tenant_id,
                agent_id=agent_id,
                session_id=session_id
            )
            db.add(record)
            
        record.context_data = json.dumps(context_data)
        
        try:
            db.commit()
            return True
        except Exception:
            db.rollback()
            raise
            
    @staticmethod
    def load_session_context(db: Session, tenant_id: str, agent_id: str, session_id: str) -> Dict[str, Any]:
        """Loads short-term memory, ensuring Tenant ID matches."""
        record = db.query(AgentMemory).filter_by(
            tenant_id=tenant_id, agent_id=agent_id, session_id=session_id
        ).first()
        
        if not record:
            return {}
        return json.loads(record.context_data)
