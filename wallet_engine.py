"""
wallet_engine.py - Local Payment & Wallet Engine Integration for NaijaBoost AI.

Provides:
- Dynamic USD/NGN exchange rate fetching with configurable fallback rate.
- `credit_wallet(user_id, amount_ngn, gateway_ref)`: Local deposit verification/simulation.
- `deduct_order_cost(user_id, cost_usd)`: Atomic balance verification and deduction.
- Atomic SQLite transactions updating `user_wallets` and `wallet_transactions` tables.
"""
from __future__ import annotations

import logging
import os
import uuid
import requests
from typing import Optional, Dict, Any, List

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import IntegrityError

from models import Wallet, WalletTransaction
from services.smm_partners.base import InsufficientFundsError
from services.provider_orchestrator import ProviderOrchestrator

logger = logging.getLogger(__name__)

DEFAULT_FALLBACK_RATE: float = 1500.0

def get_db_url() -> str:
    """Resolve the PostgreSQL DATABASE_URL."""
    url = os.environ.get("DATABASE_URL")
    if not url:
        if os.environ.get("ENVIRONMENT", "production") == "production":
            raise ValueError("FATAL: DATABASE_URL environment variable is missing in production.")
        return "postgresql://localhost:5432/naijaboost"
    return url

class WalletEngine:
    """
    Core Wallet & Exchange Engine using SQLAlchemy for atomic transactions.
    """
    def __init__(
        self,
        db_url: Optional[str] = None,
        fallback_rate: float = DEFAULT_FALLBACK_RATE,
        timeout: float = 4.0,
    ) -> None:
        self.db_url = db_url or get_db_url()
        self.engine = create_engine(self.db_url, pool_pre_ping=True)
        self.Session = sessionmaker(bind=self.engine)
        try:
            env_rate = os.getenv("FALLBACK_USD_NGN_RATE")
            self.fallback_rate = float(env_rate) if env_rate else fallback_rate
        except (ValueError, TypeError):
            self.fallback_rate = fallback_rate
        self.timeout = timeout
        self.provider_orchestrator = ProviderOrchestrator()

    def get_exchange_rate(self) -> float:
        """Fetch dynamic USD/NGN exchange rate from live rate API."""
        urls = [
            "https://open.er-api.com/v6/latest/USD",
            "https://api.exchangerate-api.com/v4/latest/USD",
        ]
        for url in urls:
            try:
                resp = requests.get(url, timeout=self.timeout)
                if resp.status_code == 200:
                    data = resp.json()
                    rates = data.get("rates", {})
                    ngn_rate = rates.get("NGN")
                    if ngn_rate and isinstance(ngn_rate, (int, float)) and ngn_rate > 0:
                        return float(ngn_rate)
            except Exception as exc:
                logger.debug(f"Could not fetch rate from {url}: {exc}")
        
        return self.fallback_rate

    def get_wallet_balance(self, user_id: str) -> Dict[str, Any]:
        """Retrieve current wallet balance for `user_id`."""
        if not user_id:
            raise ValueError("user_id cannot be empty.")

        with self.Session() as session:
            wallet = session.query(Wallet).filter(Wallet.user_id == user_id).first()
            if wallet:
                return {"user_id": user_id, "balance_ngn": wallet.balance_ngn, "balance_usd": wallet.balance_usd}
        return {"user_id": user_id, "balance_ngn": 0.0, "balance_usd": 0.0}

    def get_user_transactions(self, user_id: str, limit: int = 50) -> List[Dict[str, Any]]:
        """Retrieve recent transactions for a specific user."""
        if not user_id:
            raise ValueError("user_id cannot be empty.")
            
        with self.Session() as session:
            wallet = session.query(Wallet).filter(Wallet.user_id == user_id).first()
            if not wallet:
                return []
                
            txns = session.query(WalletTransaction).filter(
                WalletTransaction.wallet_id == wallet.wallet_id
            ).order_by(WalletTransaction.created_at.desc()).limit(limit).all()
            
            return [
                {
                    "id": txn.id,
                    "transaction_id": txn.transaction_id,
                    "amount_ngn": txn.amount_ngn,
                    "amount_usd": txn.amount_usd,
                    "exchange_rate": txn.exchange_rate,
                    "gateway": txn.gateway,
                    "type": txn.type,
                    "status": txn.status,
                    "created_at": txn.created_at.isoformat() if txn.created_at else None
                }
                for txn in txns
            ]
    def credit_wallet(
        self,
        user_id: str,
        amount_ngn: float,
        gateway_ref: str,
        gateway: str = "paystack",
    ) -> Dict[str, Any]:
        """
        Credit wallet and append to ledger using SQLAlchemy ORM.
        """
        if not user_id or not gateway_ref or amount_ngn <= 0:
            raise ValueError("Invalid parameters for wallet credit.")

        exchange_rate = self.get_exchange_rate()
        amount_usd = round(amount_ngn / exchange_rate, 4)

        with self.Session() as session:
            # Check idempotency
            existing_txn = session.query(WalletTransaction).filter(WalletTransaction.transaction_id == gateway_ref).first()
            if existing_txn:
                logger.warning(f"Transaction '{gateway_ref}' already processed.")
                wallet = session.query(Wallet).filter(Wallet.wallet_id == existing_txn.wallet_id).first()
                return {
                    "user_id": user_id,
                    "balance_ngn": wallet.balance_ngn if wallet else 0.0,
                    "balance_usd": wallet.balance_usd if wallet else 0.0,
                    "transaction_id": gateway_ref,
                    "status": "already_processed",
                }

            wallet = session.query(Wallet).filter(Wallet.user_id == user_id).with_for_update().first()
            if not wallet:
                wallet_id = f"WLT-{uuid.uuid4().hex[:8].upper()}"
                wallet = Wallet(wallet_id=wallet_id, user_id=user_id, balance_ngn=0.0, balance_usd=0.0)
                session.add(wallet)
                session.flush()

            wallet.balance_ngn = round(wallet.balance_ngn + amount_ngn, 2)
            wallet.balance_usd = round(wallet.balance_usd + amount_usd, 4)

            txn = WalletTransaction(
                transaction_id=gateway_ref,
                wallet_id=wallet.wallet_id,
                amount_ngn=amount_ngn,
                amount_usd=amount_usd,
                exchange_rate=exchange_rate,
                gateway=gateway,
                type="deposit",
                status="success"
            )
            session.add(txn)
            try:
                session.commit()
            except IntegrityError:
                session.rollback()
                raise ValueError("Idempotency conflict during credit.")

            return {
                "user_id": user_id,
                "balance_ngn": wallet.balance_ngn,
                "balance_usd": wallet.balance_usd,
                "transaction_id": gateway_ref,
                "status": "success",
            }

    def deduct_order_cost(
        self,
        user_id: str,
        cost_usd: float,
        transaction_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Atomically deduct the balance using SQLAlchemy ORM.
        """
        if not user_id or cost_usd <= 0:
            raise ValueError("Invalid parameters for deduction.")

        exchange_rate = self.get_exchange_rate()
        cost_ngn = round(cost_usd * exchange_rate, 2)
        txn_ref = transaction_id or f"ORDER_DEDUCT_{uuid.uuid4().hex[:14].upper()}"

        with self.Session() as session:
            wallet = session.query(Wallet).filter(Wallet.user_id == user_id).with_for_update().first()
            if not wallet or wallet.balance_ngn < (cost_ngn - 1e-4):
                raise InsufficientFundsError(f"Insufficient funds in user wallet '{user_id}'. Required: NGN {cost_ngn:,.2f}")

            wallet.balance_ngn = round(wallet.balance_ngn - cost_ngn, 2)
            wallet.balance_usd = round(max(0.0, wallet.balance_usd - cost_usd), 4)

            txn = WalletTransaction(
                transaction_id=txn_ref,
                wallet_id=wallet.wallet_id,
                amount_ngn=-cost_ngn,
                amount_usd=-cost_usd,
                exchange_rate=exchange_rate,
                gateway="system",
                type="deduction",
                status="success"
            )
            session.add(txn)
            session.commit()

            return {
                "user_id": user_id,
                "deducted_ngn": cost_ngn,
                "new_balance_ngn": wallet.balance_ngn,
                "status": "success",
            }

    def check_provider_balance(self, provider_id: str = "mtp") -> Dict[str, Any]:
        """Look up current balance from the mapped SMM provider API endpoint."""
        return self.provider_orchestrator.check_provider_balance(provider_id)

    def forward_order_to_provider(
        self,
        service_id: str,
        quantity: int,
        target_url: str,
        provider_id: str = "mtp",
        **kwargs: Any,
    ) -> Dict[str, Any]:
        """Forward incoming client order automatically to the mapped fulfillment endpoint."""
        return self.provider_orchestrator.forward_order_to_provider(
            service_id=service_id,
            quantity=quantity,
            target_url=target_url,
            provider_id=provider_id,
            **kwargs,
        )
