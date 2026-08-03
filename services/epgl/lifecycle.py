import uuid
from sqlalchemy.orm import Session
from models import LifecycleAsset

class PlatformLifecycleManagement:
    """
    EPGL Module 4: Platform Lifecycle Management
    Controls the state of platform assets (PROPOSED -> ACTIVE -> RETIRED).
    """
    
    VALID_STATES = ["PROPOSED", "DEVELOPMENT", "ACTIVE", "DEPRECATED", "RETIRED"]
    
    @staticmethod
    def register_asset(db: Session, asset_name: str, asset_type: str, owner: str) -> str:
        """Registers a new asset into the lifecycle."""
        asset_id = f"AST-{uuid.uuid4().hex[:8].upper()}"
        record = LifecycleAsset(
            id=asset_id,
            asset_name=asset_name,
            asset_type=asset_type,
            state="PROPOSED",
            owner=owner
        )
        try:
            db.add(record)
            db.commit()
            return asset_id
        except Exception:
            db.rollback()
            raise
            
    @staticmethod
    def transition_state(db: Session, asset_id: str, new_state: str) -> bool:
        """Transitions an asset to a new state."""
        if new_state not in PlatformLifecycleManagement.VALID_STATES:
            raise ValueError(f"Invalid lifecycle state: {new_state}")
            
        record = db.query(LifecycleAsset).filter_by(id=asset_id).first()
        if not record:
            raise ValueError("Asset not found")
            
        record.state = new_state
        try:
            db.commit()
            return True
        except Exception:
            db.rollback()
            raise
