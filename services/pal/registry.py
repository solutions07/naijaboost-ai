import logging
from typing import Dict, List, Optional
from services.pal.interface import ProviderInterface
from services.pal.exceptions import ProviderRegistryError

logger = logging.getLogger(__name__)

class ProviderRegistry:
    """
    Enterprise Provider Registry.
    Manages provider instances, state, priority routing, and automatic failover.
    """
    _providers: Dict[str, ProviderInterface] = {}
    _enabled: Dict[str, bool] = {}
    _priorities: Dict[str, int] = {}

    @classmethod
    def register(cls, name: str, provider: ProviderInterface, priority: int = 10, enabled: bool = True) -> None:
        """Register a new provider."""
        cls._providers[name] = provider
        cls._enabled[name] = enabled
        cls._priorities[name] = priority
        logger.info(f"Registered provider: {name} (Priority: {priority})")

    @classmethod
    def unregister(cls, name: str) -> None:
        """Remove a provider from the registry."""
        if name in cls._providers:
            del cls._providers[name]
            del cls._enabled[name]
            del cls._priorities[name]
            logger.info(f"Unregistered provider: {name}")

    @classmethod
    def enable(cls, name: str) -> None:
        """Enable a provider for traffic."""
        if name in cls._enabled:
            cls._enabled[name] = True

    @classmethod
    def disable(cls, name: str) -> None:
        """Disable a provider (prevent traffic routing)."""
        if name in cls._enabled:
            cls._enabled[name] = False

    @classmethod
    def set_priority(cls, name: str, priority: int) -> None:
        """Update provider priority score (lower is higher priority)."""
        if name in cls._priorities:
            cls._priorities[name] = priority

    @classmethod
    def list_providers(cls, only_enabled: bool = False) -> List[str]:
        """List registered provider names."""
        if only_enabled:
            return [name for name, enabled in cls._enabled.items() if enabled]
        return list(cls._providers.keys())

    @classmethod
    def select_provider(cls, service_id: str, quantity: int) -> tuple[str, ProviderInterface]:
        """
        Selects the best active provider based on priority, health, and capability.
        """
        active_names = [
            name for name, enabled in cls._enabled.items() if enabled
        ]
        
        # Sort by priority (ascending, so 1 is before 10)
        sorted_names = sorted(active_names, key=lambda n: cls._priorities[n])

        for name in sorted_names:
            provider = cls._providers[name]
            try:
                # 1. Health check
                if not provider.health_check():
                    logger.warning(f"Provider {name} failed health check. Skipping.")
                    continue
                
                # 2. Capability check
                cap = provider.get_capabilities()
                if cap.maintenance_status:
                    logger.info(f"Provider {name} is in maintenance. Skipping.")
                    continue
                    
                if quantity < cap.minimum_order_size or quantity > cap.maximum_order_size:
                    logger.debug(f"Provider {name} cannot handle quantity {quantity}.")
                    continue
                
                # In a full implementation, we'd check if `service_id` is in `cap.supported_services` 
                # but for this abstraction, we assume routing handles that or maps the internal service ID 
                # to the provider's service ID elsewhere.
                
                return name, provider

            except Exception as e:
                logger.error(f"Error evaluating provider {name}: {e}")
                continue

        raise ProviderRegistryError("No valid, healthy provider found to fulfill the request.")

    @classmethod
    def get_provider(cls, name: str) -> ProviderInterface:
        """Get a specific provider by name."""
        if name not in cls._providers:
            raise ProviderRegistryError(f"Provider {name} not found.")
        return cls._providers[name]
