from sqlalchemy.orm import Session
from typing import Dict, Any

from .registry import FederationRegistry
from .gateway import InteroperabilityGateway
from .identity import IdentityFederation
from .exchange import DataExchangeFramework
from .ai_fed import AIFederation
from .policy import PolicyFederation
from .events import EventFederation
from .governance import FederationGovernance
from .observability import FederationObservability
from .catalog import FederationCatalog
from .efte import EnterpriseFederationTrustEngine
from .efdar import EnterpriseFederationDigitalAgreementRegistry

class EIFP_API:
    """
    EIFP API
    RESTful boundary for the Enterprise Interoperability & Federation Platform.
    """
    
    @staticmethod
    def establish_federation_link(db: Session, partner_name: str, domain: str, public_key: str, data_schema: str) -> Dict[str, Any]:
        """
        End-to-End Orchestration of establishing a new trusted partner connection.
        """
        # 1. Register Partner
        partner_id = FederationRegistry.register_partner(db, partner_name, domain, public_key)
        
        # 2. Map Default Admin Identity
        idm_id = IdentityFederation.map_external_role(db, partner_id, "External_Admin", "Federated_Proxy_Admin")
        
        # 3. Create Data Contract
        contract_id = DataExchangeFramework.register_data_contract(db, partner_id, data_schema, require_scrubbing=True)
        
        # 4. Sign Digital Agreement (EFDAR)
        agr_id = EnterpriseFederationDigitalAgreementRegistry.create_agreement(db, partner_id, "DATA_SHARING", "v1.0", 365)
        
        # 5. Initialize Trust Score (EFTE)
        trust_id = EnterpriseFederationTrustEngine.evaluate_partner_trust(db, partner_id, 100.0)
        
        # 6. Audit Event
        EventFederation.emit_and_audit(db, partner_id, "FEDERATION_ESTABLISHED", {"agreement_id": agr_id, "contract_id": contract_id})
        
        return {
            "status": "FEDERATION_ACTIVE",
            "partner_id": partner_id,
            "agreement_id": agr_id,
            "contract_id": contract_id,
            "trust_score_id": trust_id
        }
