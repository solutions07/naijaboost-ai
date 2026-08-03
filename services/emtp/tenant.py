import uuid
from sqlalchemy.orm import Session
from models import TenantRecord

class TenantManagement:
    """
    EMTP Module 1: Tenant Management
    Controls the lifecycle and registry of isolated SaaS tenants.
    """
    
    @staticmethod
    def provision_tenant(db: Session, name: str) -> str:
        """Registers and provisions a new tenant."""
        tenant_id = f"TNT-{uuid.uuid4().hex[:8].upper()}"
        
        record = TenantRecord(
            id=tenant_id,
            name=name,
            status="ACTIVE"
        )
        
        try:
            db.add(record)
            db.commit()
            return tenant_id
        except Exception:
            db.rollback()
            raise
            
    @staticmethod
    def suspend_tenant(db: Session, tenant_id: str) -> bool:
        """Instantly blocks all access for a tenant."""
        record = db.query(TenantRecord).filter_by(id=tenant_id).first()
        if not record:
            raise ValueError("Tenant not found")
            
        record.status = "SUSPENDED"
        try:
            db.commit()
            return True
        except Exception:
            db.rollback()
            raise
