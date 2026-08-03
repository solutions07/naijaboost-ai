from typing import Dict, Any, List
from sqlalchemy.orm import Session
from models import LifecycleAsset

class EnterpriseArchitectureRegistry:
    """
    EPGL Module 5: Enterprise Architecture Registry
    The runtime source of truth for all enterprise components and dependencies.
    """
    
    @staticmethod
    def get_architecture_topology(db: Session) -> Dict[str, Any]:
        """Returns the current state of the architecture."""
        assets = db.query(LifecycleAsset).all()
        
        topology = {
            "services": [],
            "apis": [],
            "connectors": [],
            "models": []
        }
        
        for asset in assets:
            entry = {
                "id": asset.id,
                "name": asset.asset_name,
                "state": asset.state,
                "owner": asset.owner
            }
            if asset.asset_type == "SERVICE":
                topology["services"].append(entry)
            elif asset.asset_type == "API":
                topology["apis"].append(entry)
            elif asset.asset_type == "CONNECTOR":
                topology["connectors"].append(entry)
            elif asset.asset_type == "MODEL":
                topology["models"].append(entry)
                
        return topology
