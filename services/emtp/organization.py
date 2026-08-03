import uuid
from sqlalchemy.orm import Session
from models import OrganizationUnit

class OrganizationManagement:
    """
    EMTP Module 4: Organization Management
    Handles the internal hierarchy of a tenant (Orgs, Depts, Teams).
    """
    
    @staticmethod
    def create_unit(db: Session, tenant_id: str, name: str, unit_type: str, parent_id: str = None) -> str:
        """Creates a new node in the tenant's hierarchy."""
        unit_id = f"ORG-{uuid.uuid4().hex[:8].upper()}"
        
        record = OrganizationUnit(
            id=unit_id,
            tenant_id=tenant_id,
            parent_id=parent_id,
            name=name,
            unit_type=unit_type
        )
        
        try:
            db.add(record)
            db.commit()
            return unit_id
        except Exception:
            db.rollback()
            raise
