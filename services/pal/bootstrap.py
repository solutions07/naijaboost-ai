from services.provider_orchestrator import ProviderOrchestrator
from services.pal.registry import ProviderRegistry

def bootstrap_providers():
    """Initializes and registers all 14 PAL providers using ProviderOrchestrator configuration."""
    orchestrator = ProviderOrchestrator()
    
    # Priority configuration for registry
    # Lower number = higher priority
    provider_configs = {
        "mtp": 1,
        "jasasmm": 2,
        "indosmm": 3,
        "godsmm": 4,
        "smmmain": 5,
        "smmkings": 6,
        "jap": 7,
        "instantfans": 8,
        "nicesmmpanel": 9,
        "yoyomedia": 10,
        "peakerr": 11,
        "prm4u": 12,
        "likesng": 13,
        "owlet": 14
    }
    
    for provider_name, priority in provider_configs.items():
        try:
            client = orchestrator.get_provider_client(provider_name)
            # The client is an instance of BasePALClient, which implements ProviderInterface
            ProviderRegistry.register(
                name=provider_name, 
                provider=client, 
                priority=priority
            )
        except Exception as e:
            print(f"Failed to register provider {provider_name}: {e}")
