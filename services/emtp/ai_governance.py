import uuid
import json
from typing import List
from sqlalchemy.orm import Session
from models import TenantAIPolicy

class TenantAIGovernance:
    """
    EMTP Module 7: Tenant AI Governance
    Govern AI provider selection and token usage per tenant.
    """
    
    @staticmethod
    def set_tenant_ai_policy(db: Session, tenant_id: str, preferred_provider: str, allowed_models: List[str], monthly_budget: float) -> str:
        """Configures the AI governance boundaries for a tenant."""
        policy_id = f"AIP-{uuid.uuid4().hex[:8].upper()}"
        
        record = TenantAIPolicy(
            id=policy_id,
            tenant_id=tenant_id,
            preferred_provider=preferred_provider,
            allowed_models=json.dumps(allowed_models),
            monthly_budget=monthly_budget
        )
        
        try:
            db.add(record)
            db.commit()
            return policy_id
        except Exception:
            db.rollback()
            raise
            
    @staticmethod
    def check_ai_budget(db: Session, tenant_id: str, estimated_cost: float) -> bool:
        """
        Validates if an incoming AI inference request exceeds the tenant's monthly budget.
        """
        # Note: In a real system, current_spend would be dynamically aggregated.
        current_spend = 15.00 # Mock spend
        
        policy = db.query(TenantAIPolicy).filter_by(tenant_id=tenant_id).first()
        if not policy or not policy.monthly_budget:
            return True # No limit configured
            
        if (current_spend + estimated_cost) > policy.monthly_budget:
            raise PermissionError(f"Tenant {tenant_id} has exceeded their AI Cost Budget.")
        return True
