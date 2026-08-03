import uuid
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from models import TenantLicense

class SubscriptionLicensing:
    """
    EMTP Module 6: Subscription & Licensing
    Manages monetization plans and feature gating.
    """
    
    @staticmethod
    def assign_license(db: Session, tenant_id: str, plan_tier: str, duration_days: int = 365) -> str:
        """Assigns a paid license to a tenant."""
        license_id = f"LIC-{uuid.uuid4().hex[:8].upper()}"
        expires = datetime.utcnow() + timedelta(days=duration_days)
        
        record = TenantLicense(
            id=license_id,
            tenant_id=tenant_id,
            plan_tier=plan_tier,
            status="ACTIVE",
            expires_at=expires
        )
        
        try:
            db.add(record)
            db.commit()
            return license_id
        except Exception:
            db.rollback()
            raise
            
    @staticmethod
    def has_entitlement(db: Session, tenant_id: str, required_tier: str) -> bool:
        """Checks if a tenant's active license grants a specific feature."""
        # Simple string matching for now (e.g. ENTERPRISE > PRO > BASIC)
        record = db.query(TenantLicense).filter_by(tenant_id=tenant_id, status="ACTIVE").first()
        if not record:
            return False
            
        tiers = {"BASIC": 1, "PRO": 2, "ENTERPRISE": 3}
        if tiers.get(record.plan_tier, 0) >= tiers.get(required_tier, 99):
            return True
        return False
