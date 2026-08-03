import uuid
from sqlalchemy.orm import Session
from models import ReleaseRecord

class ReleaseDeploymentGovernance:
    """
    EPGL Module 2: Release & Deployment Governance
    Controls software rollouts, approvals, and rollback paths.
    """
    
    @staticmethod
    def register_release(db: Session, version_tag: str, rollback_version: str = None) -> str:
        """Registers a new release candidate."""
        record_id = f"REL-{uuid.uuid4().hex[:8].upper()}"
        record = ReleaseRecord(
            id=record_id,
            version_tag=version_tag,
            status="PENDING",
            rollback_version=rollback_version
        )
        
        try:
            db.add(record)
            db.commit()
            return record_id
        except Exception:
            db.rollback()
            raise
            
    @staticmethod
    def approve_release(db: Session, release_id: str, approved_by: str) -> bool:
        """Digitally signs and approves a deployment."""
        record = db.query(ReleaseRecord).filter_by(id=release_id).first()
        if not record:
            raise ValueError("Release not found")
            
        record.status = "APPROVED"
        record.approved_by = approved_by
        
        try:
            db.commit()
            return True
        except Exception:
            db.rollback()
            raise
            
    @staticmethod
    def trigger_rollback(db: Session, release_id: str) -> str:
        """Initiates a rollback to the designated previous version."""
        record = db.query(ReleaseRecord).filter_by(id=release_id).first()
        if not record or not record.rollback_version:
            raise ValueError("Release not found or no rollback path defined")
            
        record.status = "ROLLED_BACK"
        
        try:
            db.commit()
            return record.rollback_version
        except Exception:
            db.rollback()
            raise
