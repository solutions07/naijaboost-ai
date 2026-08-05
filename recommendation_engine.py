"""
recommendation_engine.py - Campaign Recommendation Engine (Phase 4C)

Builds ranked provider/service recommendations strictly from the EXISTING
normalized service catalog (service_catalog.json) and provider capability
map (provider_capabilities.json), via routing_engine.find_all_matches().

Does NOT hardcode services. Does NOT duplicate routing_engine's
best-provider-for-cost logic used by the live campaign execution path
(get_best_provider_for_service / calculate_cost_and_get_service_id) --
this module is purely a read-only ranking layer on top of it, intended for
conversational "what are my options?" answers (cheapest / fastest /
highest quality / balanced).

Hierarchy respected: Platform -> Category -> Service -> Quality -> Provider
-> Price -> Delivery -> Recommendation.
"""
from __future__ import annotations

from typing import Any, Dict, List, Optional

from routing_engine import routing_engine


# Delivery speed cannot be read directly from the catalog (no field for it),
# so we derive a conservative proxy from dripfeed/refill support and rate
# tier without inventing data: providers offering dripfeed are treated as
# steadier/faster-start, and among equally-priced options we prefer refill
# support as a quality signal. This is documented explicitly so it is never
# mistaken for guaranteed real-world delivery time data.
def _quality_score(entry: Dict[str, Any]) -> float:
    score = 0.0
    if entry.get("refill"):
        score += 1.0
    if entry.get("dripfeed"):
        score += 0.5
    return score


class RecommendationEngine:
    def __init__(self, engine: Any = routing_engine) -> None:
        self.routing_engine = engine

    def get_options(self, service_type: str) -> List[Dict[str, Any]]:
        """Returns every catalog match for a service_type, unranked."""
        return self.routing_engine.find_all_matches(service_type)

    def recommend(
        self,
        service_type: str,
        quantity: int = 1000,
        strategy: str = "balanced",
    ) -> Dict[str, Any]:
        """
        strategy: one of "cheapest", "fastest", "highest_quality", "balanced"

        Returns:
            {
              "status": "ok" | "no_match",
              "strategy": str,
              "recommendation": {...} | None,
              "alternatives": [...],
            }
        """
        options = self.get_options(service_type)
        if not options:
            return {
                "status": "no_match",
                "strategy": strategy,
                "recommendation": None,
                "alternatives": [],
            }

        for opt in options:
            opt["estimated_cost_usd"] = round((opt.get("rate", 0) / 1000.0) * quantity, 4)
            opt["quality_score"] = _quality_score(opt)

        if strategy == "cheapest":
            ranked = sorted(options, key=lambda o: o["estimated_cost_usd"])
        elif strategy == "fastest":
            # Proxy: dripfeed-capable services start delivering sooner and
            # steadier; among those, cheaper first. Non-dripfeed pushed last.
            ranked = sorted(
                options,
                key=lambda o: (not o.get("dripfeed", False), o["estimated_cost_usd"]),
            )
        elif strategy == "highest_quality":
            ranked = sorted(
                options,
                key=lambda o: (-o["quality_score"], o["estimated_cost_usd"]),
            )
        else:  # balanced
            ranked = sorted(
                options,
                key=lambda o: (o["estimated_cost_usd"] - o["quality_score"] * 0.001),
            )

        best = ranked[0]
        alternatives = ranked[1:4]  # up to 3 runner-ups

        return {
            "status": "ok",
            "strategy": strategy,
            "recommendation": best,
            "alternatives": alternatives,
        }

    def recommend_all_strategies(self, service_type: str, quantity: int = 1000) -> Dict[str, Any]:
        """Convenience helper returning cheapest/fastest/highest_quality/balanced side-by-side."""
        return {
            strategy: self.recommend(service_type, quantity, strategy)
            for strategy in ("cheapest", "fastest", "highest_quality", "balanced")
        }


# Singleton instance, mirrors routing_engine's pattern.
recommendation_engine = RecommendationEngine()
