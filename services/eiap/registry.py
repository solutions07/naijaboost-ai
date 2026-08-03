from typing import List, Dict, Any
from sqlalchemy.orm import Session
from models import ConnectorRegistryRecord

class EnterpriseConnectorRegistry:
    """
    EIAP Module 9: Enterprise Connector Registry
    Centralized runtime inventory for all enterprise connectors.
    """
    
    @staticmethod
    def register_connector(db: Session, connector_id: str, name: str, version: str, auth_type: str, owner: str) -> None:
        """Registers a new connector into the runtime inventory."""
        record = db.query(ConnectorRegistryRecord).filter(ConnectorRegistryRecord.id == connector_id).first()
        if not record:
            record = ConnectorRegistryRecord(
                id=connector_id,
                name=name,
                version=version,
                auth_type=auth_type,
                owner=owner
            )
            db.add(record)
        else:
            record.version = version
            record.auth_type = auth_type
            
        try:
            db.commit()
        except Exception:
            db.rollback()
            raise

    @staticmethod
    def update_health(db: Session, connector_id: str, health_status: str, is_success: bool = True) -> None:
        """Updates the operational status and timestamps of a connector."""
        record = db.query(ConnectorRegistryRecord).filter(ConnectorRegistryRecord.id == connector_id).first()
        if record:
            import datetime
            record.health_status = health_status
            if is_success:
                record.last_successful_sync = datetime.datetime.utcnow()
            else:
                record.last_failure = datetime.datetime.utcnow()
            db.commit()
            
    @staticmethod
    def list_connectors(db: Session) -> List[Dict[str, Any]]:
        records = db.query(ConnectorRegistryRecord).all()
        return [
            {
                "id": r.id,
                "name": r.name,
                "version": r.version,
                "status": r.status,
                "health_status": r.health_status,
                "owner": r.owner
            } for r in records
        ]
