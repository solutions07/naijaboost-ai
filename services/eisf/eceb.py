from sqlalchemy.orm import Session
from models import CustomerEnvironmentBlueprint
import uuid
import json
from typing import Dict, Any

class EnterpriseCustomerEnvironmentBlueprint:
    """
    EISF Module 12: Enterprise Customer Environment Blueprint (ECEB)
    Generates a complete mapping of a tenant's deployed modules, agents, extensions, and configurations.
    """
    
    @staticmethod
    def generate_blueprint(db: Session, tenant_id: str, deployment_id: str, inventory: Dict[str, Any]) -> str:
        """Captures the current unified state of a customer's environment."""
        bp_id = f"ECEB-{uuid.uuid4().hex[:8].upper()}"
        
        bp = CustomerEnvironmentBlueprint(
            id=bp_id,
            tenant_id=tenant_id,
            deployment_id=deployment_id,
            inventory_payload=json.dumps(inventory)
        )
        
        try:
            db.add(bp)
            db.commit()
            return bp_id
        except Exception:
            db.rollback()
            raise
