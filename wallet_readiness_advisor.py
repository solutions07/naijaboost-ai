"""
wallet_readiness_advisor.py - Wallet Readiness Intelligence (Phase 5B)

Read-only advisory layer that estimates campaign cost as soon as
platform+goal+quantity are known (before target_url is even collected)
and compares it against the user's live wallet balance, so the user is
warned conversationally rather than only hitting the existing 402
Insufficient Funds response in main.py.

Wraps (does not duplicate):
    - RecommendationEngine (Phase 4C) for cost estimation
    - WalletEngine.get_wallet_balance / get_exchange_rate (existing,
      read-only, unmodified)

Design principle: this module must NEVER raise into the conversation
flow. Any failure degrades to `None` (advisory omitted) so the core
Phase 4A/4B slot-filling conversation keeps working even if wallet or
catalog lookups fail.
"""
from __future__ import annotations

import logging
from typing import Any, Dict, Optional

from recommendation_engine import recommendation_engine as _default_recommendation_engine

logger = logging.getLogger(__name__)


class WalletReadinessAdvisor:
    def __init__(self, wallet_engine: Any, recommendation_engine: Any = _default_recommendation_engine) -> None:
        self.wallet_engine = wallet_engine
        self.recommendation_engine = recommendation_engine

    def get_advisory(self, user_id: str, service_type: str, quantity: int) -> Optional[Dict[str, Any]]:
        """
        Returns:
            {
              "estimated_cost_usd": float,
              "estimated_cost_ngn": float,
              "wallet_balance_ngn": float,
              "exchange_rate": float,
              "sufficient": bool,
              "deficit_ngn": float | None,
              "cta": "fund_wallet" | None,
              "recommended_provider": str | None,
            }
        or None if the advisory could not be computed (degrade gracefully).
        """
        try:
            rec = self.recommendation_engine.recommend(service_type, quantity=quantity, strategy="balanced")
        except Exception as exc:
            logger.warning(f"WalletReadinessAdvisor: recommendation lookup failed: {exc}")
            return None

        if rec.get("status") != "ok" or not rec.get("recommendation"):
            return None

        estimated_cost_usd = rec["recommendation"].get("estimated_cost_usd", 0.0)
        recommended_provider = rec["recommendation"].get("provider_id")

        try:
            exchange_rate = self.wallet_engine.get_exchange_rate()
        except Exception as exc:
            logger.warning(f"WalletReadinessAdvisor: exchange rate lookup failed: {exc}")
            return None

        estimated_cost_ngn = round(estimated_cost_usd * exchange_rate, 2)

        try:
            wallet = self.wallet_engine.get_wallet_balance(user_id)
        except Exception as exc:
            logger.warning(f"WalletReadinessAdvisor: wallet balance lookup failed for '{user_id}': {exc}")
            return None

        wallet_balance_ngn = wallet.get("balance_ngn", 0.0)
        sufficient = wallet_balance_ngn >= (estimated_cost_ngn - 1e-4)
        deficit_ngn = None if sufficient else round(estimated_cost_ngn - wallet_balance_ngn, 2)

        return {
            "estimated_cost_usd": estimated_cost_usd,
            "estimated_cost_ngn": estimated_cost_ngn,
            "wallet_balance_ngn": wallet_balance_ngn,
            "exchange_rate": exchange_rate,
            "sufficient": sufficient,
            "deficit_ngn": deficit_ngn,
            "cta": None if sufficient else "fund_wallet",
            "recommended_provider": recommended_provider,
        }

    @staticmethod
    def format_message(advisory: Dict[str, Any]) -> str:
        """Builds the friendly conversational message for a computed advisory."""
        cost = advisory["estimated_cost_ngn"]
        balance = advisory["wallet_balance_ngn"]
        if advisory["sufficient"]:
            return f"This will cost approximately ₦{cost:,.2f}. Your wallet balance (₦{balance:,.2f}) covers it."
        deficit = advisory["deficit_ngn"]
        return (
            f"This will cost approximately ₦{cost:,.2f}. Your current balance is ₦{balance:,.2f} — "
            f"you're ₦{deficit:,.2f} short. You can fund your wallet to continue."
        )
