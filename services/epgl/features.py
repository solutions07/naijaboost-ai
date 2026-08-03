import uuid
from sqlalchemy.orm import Session
from models import FeatureFlag

class EnterpriseFeatureManagement:
    """
    EPGL Module 3: Enterprise Feature Management
    Provides Feature Flags, Rollouts, and Kill Switches.
    """
    
    @staticmethod
    def is_feature_enabled(db: Session, feature_name: str) -> bool:
        """Checks if a feature flag is active."""
        flag = db.query(FeatureFlag).filter_by(feature_name=feature_name).first()
        if not flag:
            return False
        if flag.kill_switch_active:
            return False
        return flag.is_enabled
        
    @staticmethod
    def set_feature_flag(db: Session, feature_name: str, is_enabled: bool, owner: str, rollout_percentage: float = 100.0) -> str:
        """Configures a feature flag."""
        flag = db.query(FeatureFlag).filter_by(feature_name=feature_name).first()
        
        if not flag:
            flag_id = f"FF-{uuid.uuid4().hex[:8].upper()}"
            flag = FeatureFlag(
                id=flag_id,
                feature_name=feature_name,
                owner=owner
            )
            db.add(flag)
            
        flag.is_enabled = is_enabled
        flag.rollout_percentage = rollout_percentage
        flag.kill_switch_active = False # Resetting kill switch on explicit update
        
        try:
            db.commit()
            return flag.id
        except Exception:
            db.rollback()
            raise
            
    @staticmethod
    def activate_kill_switch(db: Session, feature_name: str) -> bool:
        """Instantly disables a feature."""
        flag = db.query(FeatureFlag).filter_by(feature_name=feature_name).first()
        if flag:
            flag.kill_switch_active = True
            try:
                db.commit()
                return True
            except Exception:
                db.rollback()
                raise
        return False
