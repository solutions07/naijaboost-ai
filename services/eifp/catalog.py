from typing import List, Dict, Any
from sqlalchemy.orm import Session
from models import FederationPartner

class FederationCatalog:
    """
    EIFP Module 10: Federation Catalog
    Internal registry mapping all connected organizations and their exposed shared services.
    """
    
    @staticmethod
    def list_active_partners(db: Session) -> List[Dict[str, Any]]:
        """Queries all currently active and trusted federated organizations."""
        partners = db.query(FederationPartner).filter_by(status="ACTIVE").all()
        return [{"id": p.id, "name": p.name, "domain": p.domain} for p in partners]
