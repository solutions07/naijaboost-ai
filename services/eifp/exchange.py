from sqlalchemy.orm import Session
from models import DataExchangeContract
import uuid

class DataExchangeFramework:
    """
    EIFP Module 4: Data Exchange Framework
    Secures and validates data moving across the federation bridge using strict schemas.
    """
    
    @staticmethod
    def register_data_contract(db: Session, partner_id: str, schema_def: str, require_scrubbing: bool = True) -> str:
        """Establishes the technical constraints for data passing between orgs."""
        contract_id = f"DCON-{uuid.uuid4().hex[:8].upper()}"
        
        contract = DataExchangeContract(
            id=contract_id,
            partner_id=partner_id,
            schema_definition=schema_def,
            requires_pii_scrubbing=require_scrubbing
        )
        
        try:
            db.add(contract)
            db.commit()
            return contract_id
        except Exception:
            db.rollback()
            raise
