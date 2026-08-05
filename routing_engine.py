import json
import os
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)

class RoutingEngine:
    def __init__(self, catalog_path="service_catalog.json", capabilities_path="provider_capabilities.json"):
        self.catalog_path = catalog_path
        self.capabilities_path = capabilities_path
        self._catalog = {}
        self._capabilities = {}
        self.load_data()

    def load_data(self):
        if os.path.exists(self.catalog_path):
            try:
                with open(self.catalog_path, "r") as f:
                    self._catalog = json.load(f)
            except Exception as e:
                logger.error(f"Error loading catalog: {e}")
                self._catalog = {}
        
        if os.path.exists(self.capabilities_path):
            try:
                with open(self.capabilities_path, "r") as f:
                    self._capabilities = json.load(f)
            except Exception as e:
                logger.error(f"Error loading capabilities: {e}")
                self._capabilities = {}

    def get_best_provider_for_service(self, service_type: str) -> str:
        """Find the Best-in-Class provider for a given service category."""
        best_provider = "mtp" # Default fallback
        best_cost_mult = float('inf')

        for pid, data in self._capabilities.items():
            if service_type in data.get("core_strengths", []):
                cost_mult = data.get("baseline_cost_multiplier", 1.0)
                if cost_mult < best_cost_mult:
                    best_cost_mult = cost_mult
                    best_provider = pid

        return best_provider

    def calculate_cost_and_get_service_id(self, provider_id: str, service_type: str, quantity: int) -> Dict[str, Any]:
        """Look up the local catalog for the specific provider to find a matching service ID and rate."""
        if provider_id not in self._catalog:
            # Fallback static pricing if catalog not available
            return {"service_id": "0", "rate": 0.001, "cost_usd": 0.001 * quantity, "name": f"Fallback {service_type}"}

        provider_catalog = self._catalog[provider_id]
        
        # Simple heuristic to find a matching service in the catalog
        # In a real system, we'd map our generic 'service_type' to specific keywords
        keywords = service_type.replace("_", " ").split()
        
        best_service = None
        for sid, srv in provider_catalog.items():
            name = srv.get("name", "").lower()
            category = srv.get("category", "").lower()
            
            # Simple keyword matching logic
            match_score = sum(1 for kw in keywords if kw in name or kw in category)
            if match_score >= len(keywords) / 2: # At least half keywords match
                if best_service is None or srv.get("rate", float('inf')) < best_service.get("rate", float('inf')):
                    best_service = {"service_id": sid, **srv}

        if best_service:
            rate_per_1000 = best_service.get("rate", 0)
            cost_usd = (rate_per_1000 / 1000.0) * quantity
            return {
                "service_id": best_service["service_id"],
                "rate": rate_per_1000,
                "cost_usd": cost_usd,
                "name": best_service.get("name")
            }
        
        # Default fallback
        return {"service_id": "0", "rate": 0.001, "cost_usd": 0.001 * quantity, "name": f"Fallback {service_type}"}

    def find_all_matches(self, service_type: str) -> "list[Dict[str, Any]]":
        """
        Phase 4C helper (additive, read-only): returns EVERY service across
        EVERY provider in the normalized catalog that matches the given
        service_type keywords. Does not alter existing best-provider or
        cost-calculation logic used by the live campaign route.
        """
        keywords = service_type.replace("_", " ").split()
        matches = []
        for provider_id, provider_catalog in self._catalog.items():
            for sid, srv in provider_catalog.items():
                name = srv.get("name", "").lower()
                category = srv.get("category", "").lower()
                match_score = sum(1 for kw in keywords if kw in name or kw in category)
                if match_score >= max(1, len(keywords) // 2):
                    matches.append({
                        "provider_id": provider_id,
                        "service_id": sid,
                        "name": srv.get("name"),
                        "category": srv.get("category"),
                        "rate": srv.get("rate", 0),
                        "min": srv.get("min", 0),
                        "max": srv.get("max", 0),
                        "dripfeed": bool(srv.get("dripfeed", False)),
                        "refill": bool(srv.get("refill", False)),
                    })
        return matches

# Singleton instance
routing_engine = RoutingEngine()

