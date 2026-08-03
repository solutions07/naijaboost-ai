import uuid
from typing import Dict, Any, List
from sqlalchemy.orm import Session
from models import StandardRegistryRecord

class StandardsQualityRegistry:
    """
    EPGL Module 10: Enterprise Standards & Quality Registry
    Maintains centralized definitions for coding, security, and API standards.
    """
    
    @staticmethod
    def publish_standard(db: Session, standard_type: str, version: str, content: str) -> str:
        """Publishes a new standard or updates an existing one."""
        record_id = f"STD-{uuid.uuid4().hex[:8].upper()}"
        
        record = StandardRegistryRecord(
            id=record_id,
            standard_type=standard_type,
            version=version,
            content=content
        )
        
        try:
            db.add(record)
            db.commit()
            return record_id
        except Exception:
            db.rollback()
            raise
            
    @staticmethod
    def get_standard(db: Session, standard_type: str) -> str:
        """Retrieves the latest published standard for a given type."""
        record = db.query(StandardRegistryRecord).filter_by(standard_type=standard_type).order_by(StandardRegistryRecord.timestamp.desc()).first()
        if not record:
            raise KeyError(f"No standard found for type: {standard_type}")
        return record.content
