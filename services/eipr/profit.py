import logging
from typing import Optional
from .models import ProviderMetrics, RoutingPolicy

logger = logging.getLogger(__name__)

class SmartProfitEngine:
    """Calculates profitability and enforces margin rules for routing decisions."""

    @staticmethod
    def calculate_margin(provider_cost: float, selling_price: float) -> float:
        if selling_price <= 0:
            return -1.0
        return (selling_price - provider_cost) / selling_price

    @staticmethod
    def is_profitable(provider: ProviderMetrics, selling_price: float, policy: RoutingPolicy) -> bool:
        """
        Validates whether a provider meets the minimum Enterprise profit margin rules.
        """
        margin = SmartProfitEngine.calculate_margin(provider.unit_cost_usd, selling_price)
        
        if margin < policy.minimum_margin_threshold:
            logger.debug(f"[Profit Engine] Rejecting {provider.provider_name}. Margin {margin:.2%} below threshold {policy.minimum_margin_threshold:.2%}")
            return False
            
        return True
