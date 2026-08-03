from sqlalchemy.orm import Session
from models import FederatedIdentityMap
import uuid

class IdentityFederation:
    """
    EIFP Module 3: Identity Federation
    Extends SSO across enterprise boundaries with strict, Least-Privilege Role mapping.
    """
    
    @staticmethod
    def map_external_role(db: Session, partner_id: str, external_role: str, internal_proxy_role: str) -> str:
        """Maps a partner's role to an internal, restricted proxy role."""
        map_id = f"IDM-{uuid.uuid4().hex[:8].upper()}"
        
        id_map = FederatedIdentityMap(
            id=map_id,
            partner_id=partner_id,
            external_role=external_role,
            internal_proxy_role=internal_proxy_role
        )
        
        try:
            db.add(id_map)
            db.commit()
            return map_id
        except Exception:
            db.rollback()
            raise
