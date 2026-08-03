from typing import List, Dict, Any
from .models import ProviderMetrics, RoutingPolicy, EIPRRoute
from .profit import SmartProfitEngine

class ProviderScoringEngine:
    """Calculates weighted heuristic scores to rank eligible providers."""

    @staticmethod
    def _normalize_metric(value: float, min_val: float, max_val: float, invert: bool = False) -> float:
        """Scales a raw metric to a 0.0 - 1.0 range."""
        if max_val == min_val:
            return 1.0
        normalized = (value - min_val) / (max_val - min_val)
        normalized = max(0.0, min(1.0, normalized))
        return 1.0 - normalized if invert else normalized

    @staticmethod
    def score_providers(
        providers: List[ProviderMetrics],
        selling_price: float,
        policy: RoutingPolicy
    ) -> List[EIPRRoute]:
        """
        Calculates heuristic scores and returns a sorted list of EIPR Routes.
        """
        routes = []
        
        # Calculate dataset bounds for normalization
        max_cost = max([p.unit_cost_usd for p in providers]) if providers else 0
        min_cost = min([p.unit_cost_usd for p in providers]) if providers else 0
        
        max_time = max([p.average_completion_ms for p in providers]) if providers else 0
        min_time = min([p.average_completion_ms for p in providers]) if providers else 0
        
        for p in providers:
            margin = SmartProfitEngine.calculate_margin(p.unit_cost_usd, selling_price)
            
            # Normalize factors
            cost_score = ProviderScoringEngine._normalize_metric(p.unit_cost_usd, min_cost, max_cost, invert=True)
            time_score = ProviderScoringEngine._normalize_metric(p.average_completion_ms, min_time, max_time, invert=True)
            reliability_score = p.historical_success_rate
            health_score = 1.0 if p.health_status else 0.0
            
            # Apply Policy Weights
            final_score = (
                (cost_score * policy.profit_weight) +
                (reliability_score * policy.reliability_weight) +
                (time_score * policy.speed_weight) +
                (health_score * policy.health_weight)
            ) * 100.0 # Scale to 0-100
            
            routes.append(EIPRRoute(
                provider_name=p.provider_name,
                heuristic_score=round(final_score, 2),
                expected_margin=round(margin, 4),
                decision_reason=f"Scored {final_score:.2f} using policy {policy.policy_name}"
            ))
            
        # Sort by highest score
        routes.sort(key=lambda r: r.heuristic_score, reverse=True)
        return routes
