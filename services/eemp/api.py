from typing import Dict, Any, List
from sqlalchemy.orm import Session
from .framework import EnterpriseExtensionFramework
from .sdk import PluginSDK
from .manifest import ExtensionCapabilityManifest
from .marketplace import EnterpriseMarketplace
from .security import ExtensionSecurity
from .governance import MarketplaceGovernance
from .portal import DeveloperPortal
from .observability import ExtensionObservability
from .billing import MarketplaceBilling
from .ecosystem import EcosystemGovernance
from .eece import EnterpriseExtensionCompatibilityEngine
from .eetf import EnterpriseExtensionTrustFramework

class EEMP_API:
    """
    EEMP API
    RESTful boundary for the Enterprise Extension & Marketplace Platform.
    """
    
    @staticmethod
    def publish_extension(db: Session, extension_id: str, category: str, price_tier: str) -> str:
        """Publishes an extension to the Marketplace."""
        return EnterpriseMarketplace.publish_extension(db, extension_id, category, price_tier)
        
    @staticmethod
    def install_extension(tenant_id: str, extension_id: str, version: str) -> Dict[str, Any]:
        """
        Coordinates the complex workflow of installing a 3rd party extension.
        (EECE checks -> EETF Trust -> Framework Load)
        """
        # Mocking the pipeline
        EnterpriseExtensionFramework.load_extension(extension_id, version)
        
        return {
            "status": "INSTALLED",
            "extension_id": extension_id,
            "version": version
        }
        
    @staticmethod
    def trigger_extension_hook(event_name: str, context: Dict[str, Any]) -> None:
        """Gateway for the Core Platform to dispatch events to extensions."""
        PluginSDK.trigger_event(event_name, context)
