from sqlalchemy.orm import Session
from models import SolutionLicense
import uuid

class SolutionMarketplace:
    """
    EISF Module 7: Solution Marketplace
    The discovery and installation hub for Industry Solutions.
    """
    
    @staticmethod
    def provision_license(db: Session, tenant_id: str, pack_id: str, tier: str) -> str:
        """Provisions a license for a tenant to install a solution pack."""
        license_id = f"LIC-{uuid.uuid4().hex[:8].upper()}"
        
        sl = SolutionLicense(
            id=license_id,
            tenant_id=tenant_id,
            pack_id=pack_id,
            tier=tier
        )
        
        try:
            db.add(sl)
            db.commit()
            return license_id
        except Exception:
            db.rollback()
            raise
