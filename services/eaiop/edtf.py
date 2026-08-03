from sqlalchemy.orm import Session
from models import DigitalTwinSnapshot
import uuid
import json
from typing import Dict, Any

class EnterpriseDigitalTwinFramework:
    """
    EAIOP Module 11: Enterprise Digital Twin Framework (EDTF)
    Maintains a simulated state of the enterprise for safe scenario replay and optimization validation.
    """
    
    @staticmethod
    def snapshot_state(db: Session, tenant_id: str, state_payload: Dict[str, Any]) -> str:
        """Captures a point-in-time synchronization of the tenant's architecture and resources."""
        twin_id = f"TWIN-{uuid.uuid4().hex[:8].upper()}"
        
        snap = DigitalTwinSnapshot(
            id=twin_id,
            tenant_id=tenant_id,
            state_payload=json.dumps(state_payload)
        )
        
        try:
            db.add(snap)
            db.commit()
            return twin_id
        except Exception:
            db.rollback()
            raise
