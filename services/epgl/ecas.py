import uuid
from typing import Dict, Any
from sqlalchemy.orm import Session
from models import ECASRecord

class EnterpriseChangeAdvisorySystem:
    """
    EPGL Module 9: Enterprise Change Advisory System (ECAS)
    Manages structured change requests, risk levels, and approvals.
    """
    
    @staticmethod
    def submit_change_request(db: Session, cr_data: Dict[str, Any]) -> str:
        """Submits a formal Change Request to the board."""
        cr_id = f"CR-{uuid.uuid4().hex[:10].upper()}"
        
        record = ECASRecord(
            id=cr_id,
            business_justification=cr_data["business_justification"],
            risk_level=cr_data.get("risk_level", "MEDIUM"),
            dependencies=cr_data.get("dependencies", "None"),
            rollout_plan=cr_data["rollout_plan"],
            rollback_plan=cr_data["rollback_plan"],
            status="PENDING_APPROVAL"
        )
        
        try:
            db.add(record)
            db.commit()
            return cr_id
        except Exception:
            db.rollback()
            raise
            
    @staticmethod
    def approve_change_request(db: Session, cr_id: str, approved_by: str) -> bool:
        """Approves a Change Request."""
        record = db.query(ECASRecord).filter_by(id=cr_id).first()
        if not record:
            raise ValueError("Change Request not found")
            
        record.status = "APPROVED"
        # Optional: Log the approver in an audit trail table
        
        try:
            db.commit()
            return True
        except Exception:
            db.rollback()
            raise
