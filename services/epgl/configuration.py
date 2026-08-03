import uuid
from sqlalchemy.orm import Session
from models import ConfigRecord

class EnterpriseConfigurationManagement:
    """
    EPGL Module 1: Enterprise Configuration Management
    Central Registry for environment profiles and versioned config.
    """
    
    @staticmethod
    def get_config(db: Session, key: str, environment: str) -> str:
        """Retrieves active configuration for an environment."""
        record = db.query(ConfigRecord).filter_by(key=key, environment=environment).order_by(ConfigRecord.version.desc()).first()
        if not record:
            raise KeyError(f"Configuration key {key} not found in {environment}")
        return record.value
        
    @staticmethod
    def set_config(db: Session, key: str, value: str, environment: str, updated_by: str) -> str:
        """Sets a configuration, immutably versioning the change."""
        current = db.query(ConfigRecord).filter_by(key=key, environment=environment).order_by(ConfigRecord.version.desc()).first()
        next_version = (current.version + 1) if current else 1
        
        record_id = f"CFG-{uuid.uuid4().hex[:8].upper()}"
        record = ConfigRecord(
            id=record_id,
            key=key,
            value=value,
            environment=environment,
            version=next_version,
            updated_by=updated_by
        )
        
        try:
            db.add(record)
            db.commit()
            return record_id
        except Exception:
            db.rollback()
            raise
