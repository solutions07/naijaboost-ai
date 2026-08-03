from typing import Dict, Any
from sqlalchemy.orm import Session
from .tenant import TenantManagement
from .boundary import TenantBoundaryContract
from .isolation import TenantIsolation
from .organization import OrganizationManagement
from .iam import TenantIAM
from .licensing import SubscriptionLicensing
from .ai_governance import TenantAIGovernance
from .observability import TenantObservability
from .security import TenantSecurity
from .scalability import MultiTenantScalability
from .trge import TenantResourceGovernanceEngine
from .tmpf import TenantMigrationPortabilityFramework

class EMTP_API:
    """
    EMTP API
    RESTful boundary for the Enterprise Multi-Tenant Platform.
    """
    
    @staticmethod
    def provision_new_tenant(db: Session, name: str, plan_tier: str) -> Dict[str, str]:
        """Provisions a new tenant and assigns their initial license."""
        tenant_id = TenantManagement.provision_tenant(db, name)
        license_id = SubscriptionLicensing.assign_license(db, tenant_id, plan_tier)
        
        # Provision Root Org Unit
        org_id = OrganizationManagement.create_unit(db, tenant_id, f"{name} Root", "ORG")
        
        return {
            "tenant_id": tenant_id,
            "license_id": license_id,
            "root_org_id": org_id
        }
        
    @staticmethod
    def get_tenant_dashboard(tenant_id: str) -> Dict[str, Any]:
        """Returns the observability dashboard for a specific tenant."""
        return TenantObservability.get_tenant_health_dashboard(tenant_id)
        
    @staticmethod
    def export_tenant_data(db: Session, tenant_id: str) -> str:
        """Triggers a tenant data export job via the TMPF."""
        return TenantMigrationPortabilityFramework.start_migration(db, tenant_id, "EXPORT")
