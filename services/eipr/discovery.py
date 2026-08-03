import logging
from typing import List, Dict, Any

from services.pal.registry import ProviderRegistry
from .models import ProviderMetrics

logger = logging.getLogger(__name__)

class ProviderDiscoveryEngine:
    """Discovers available providers and their capabilities via PAL"""

    @staticmethod
    def discover_eligible_providers(service_id: str) -> List[ProviderMetrics]:
        """
        Interrogates the PAL ProviderRegistry for all providers capable of fulfilling the service_id.
        In a production scenario, unit_cost_usd is dynamically fetched via provider catalog APIs.
        For now, we simulate the catalog pricing for the architecture.
        """
        eligible = []
        all_providers = ProviderRegistry.get_all_providers()
        
        for name, client in all_providers.items():
            caps = client.get_capabilities()
            
            # If provider is under maintenance, skip
            if caps.maintenance_status:
                continue
                
            # Check service support
            if "*" in caps.supported_services or service_id in caps.supported_services:
                # Simulate catalog cost query
                # E.g. MTP = $0.50, JasaSMM = $0.45
                simulated_cost = 0.50 if name == "mtp" else 0.45
                
                metrics = ProviderMetrics(
                    provider_name=name,
                    supported_services=caps.supported_services,
                    unit_cost_usd=simulated_cost,
                    average_completion_ms=caps.estimated_processing_time_ms
                )
                eligible.append(metrics)
                
        logger.debug(f"[EIPR Discovery] Found {len(eligible)} providers for service {service_id}")
        return eligible
