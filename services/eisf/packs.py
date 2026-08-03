from sqlalchemy.orm import Session
from models import IndustryPack
import uuid
import json
from typing import Dict, Any, List

class IndustryPacks:
    """
    EISF Module 2: Industry Packs
    Configuration bundles targeting specific industries (Music, Healthcare, Logistics, etc).
    """
    
    @staticmethod
    def create_industry_pack(db: Session, template_id: str, configuration_payload: Dict[str, Any], required_plugins: List[str], required_agents: List[str]) -> str:
        """Bundles the configurations, plugins, and AI agents into a single deployable pack."""
        pack_id = f"PACK-{uuid.uuid4().hex[:8].upper()}"
        
        pack = IndustryPack(
            id=pack_id,
            template_id=template_id,
            configuration_payload=json.dumps(configuration_payload),
            required_plugins=json.dumps(required_plugins),
            required_agents=json.dumps(required_agents)
        )
        
        try:
            db.add(pack)
            db.commit()
            return pack_id
        except Exception:
            db.rollback()
            raise
