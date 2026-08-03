from sqlalchemy.orm import Session
from models import InvestmentRequest
import uuid

class InvestmentManagement:
    """
    ESPVMP Module 4: Investment Management
    Digitizes Business Cases, ROI projections, and funding approvals.
    """
    
    @staticmethod
    def submit_investment_request(db: Session, project_id: str, amount: float, roi: float) -> str:
        """Submits a capital request for a registered project."""
        inv_id = f"INV-{uuid.uuid4().hex[:8].upper()}"
        
        request = InvestmentRequest(
            id=inv_id,
            project_id=project_id,
            requested_amount=amount,
            roi_projection=roi,
            status="PENDING"
        )
        
        try:
            db.add(request)
            db.commit()
            return inv_id
        except Exception:
            db.rollback()
            raise
