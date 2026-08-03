import uuid
from sqlalchemy.orm import Session
from models import TenantQuota

class TenantResourceGovernanceEngine:
    """
    EMTP Module 11: Tenant Resource Governance Engine (TRGE)
    Enforces Soft and Hard limits on compute, storage, and API quotas.
    """
    
    @staticmethod
    def set_quota(db: Session, tenant_id: str, resource_type: str, soft_limit: float, hard_limit: float) -> str:
        """Sets or updates a quota for a tenant."""
        quota = db.query(TenantQuota).filter_by(tenant_id=tenant_id, resource_type=resource_type).first()
        
        if not quota:
            quota_id = f"QTA-{uuid.uuid4().hex[:8].upper()}"
            quota = TenantQuota(
                id=quota_id,
                tenant_id=tenant_id,
                resource_type=resource_type
            )
            db.add(quota)
            
        quota.soft_limit = soft_limit
        quota.hard_limit = hard_limit
        
        try:
            db.commit()
            return quota.id
        except Exception:
            db.rollback()
            raise
            
    @staticmethod
    def record_usage(db: Session, tenant_id: str, resource_type: str, amount: float) -> bool:
        """Records usage and raises an error if the hard limit is breached."""
        quota = db.query(TenantQuota).filter_by(tenant_id=tenant_id, resource_type=resource_type).first()
        if not quota:
            return True # No limit configured
            
        new_usage = quota.current_usage + amount
        
        if new_usage >= quota.hard_limit:
            raise PermissionError(f"Tenant {tenant_id} exceeded hard limit for {resource_type}")
            
        if new_usage >= quota.soft_limit:
            # In a real system, this triggers an alert to the Tenant Admin
            pass
            
        quota.current_usage = new_usage
        try:
            db.commit()
            return True
        except Exception:
            db.rollback()
            raise
