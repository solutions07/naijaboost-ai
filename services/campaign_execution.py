import logging
import uuid
import time
from datetime import datetime
from typing import Dict, Any, Optional

from sqlalchemy.orm import Session

from models import Wallet, WalletTransaction, Campaign, Order, ExecutionAudit
from services.bus import EnterpriseMessageBus, EnterpriseBusinessEvent
from services.eipr.router import EnterpriseIntelligentProviderRouter

logger = logging.getLogger(__name__)

class WalletReservationError(Exception):
    """Raised when a wallet reservation fails (e.g. insufficient funds)."""
    pass

class WalletReservationService:
    """Handles the two-phase commit reservation logic for wallet funds."""
    
    @staticmethod
    def reserve_funds(db: Session, wallet_id: str, amount_ngn: float, amount_usd: float) -> str:
        """
        Phase 1: Reserve funds. Deducts from available balance and moves to reserved balance.
        Returns a reservation_id (uuid) on success.
        """
        if amount_ngn <= 0 and amount_usd <= 0:
            raise ValueError("Reservation amount must be greater than zero.")
            
        wallet = db.query(Wallet).filter(Wallet.wallet_id == wallet_id).with_for_update().first()
        if not wallet:
            raise WalletReservationError(f"Wallet {wallet_id} not found.")
            
        if wallet.balance_ngn < amount_ngn or wallet.balance_usd < amount_usd:
            raise WalletReservationError("Insufficient available funds for reservation.")
            
        wallet.balance_ngn -= amount_ngn
        wallet.balance_usd -= amount_usd
        
        wallet.reserved_balance_ngn += amount_ngn
        wallet.reserved_balance_usd += amount_usd
        
        db.flush() # Flush to ensure constraints hold, but don't commit yet.
        return str(uuid.uuid4())

    @staticmethod
    def commit_funds(db: Session, wallet_id: str, amount_ngn: float, amount_usd: float, reference: str) -> None:
        """
        Phase 2 (Success): Commit reserved funds. Deducts from reserved balance and creates ledger entry.
        """
        wallet = db.query(Wallet).filter(Wallet.wallet_id == wallet_id).with_for_update().first()
        if not wallet:
            raise WalletReservationError(f"Wallet {wallet_id} not found.")
            
        if wallet.reserved_balance_ngn < amount_ngn or wallet.reserved_balance_usd < amount_usd:
            raise WalletReservationError("Insufficient reserved funds to commit.")
            
        wallet.reserved_balance_ngn -= amount_ngn
        wallet.reserved_balance_usd -= amount_usd
        
        # Create immutable ledger entry
        tx = WalletTransaction(
            transaction_id=reference,
            wallet_id=wallet_id,
            amount_ngn=amount_ngn,
            amount_usd=amount_usd,
            exchange_rate=1.0, # Placeholder, depends on system config
            gateway="internal_dispatch",
            type="deduction",
            status="completed",
            created_at=datetime.utcnow()
        )
        db.add(tx)
        db.flush()
        
        EnterpriseMessageBus.publish(EnterpriseBusinessEvent(
            event_type="WalletCommitted",
            correlation_id=reference,
            payload={"wallet_id": wallet_id, "amount_ngn": amount_ngn}
        ))

    @staticmethod
    def release_funds(db: Session, wallet_id: str, amount_ngn: float, amount_usd: float) -> None:
        """
        Phase 2 (Failure): Release reserved funds back to available balance.
        """
        wallet = db.query(Wallet).filter(Wallet.wallet_id == wallet_id).with_for_update().first()
        if not wallet:
            raise WalletReservationError(f"Wallet {wallet_id} not found.")
            
        if wallet.reserved_balance_ngn < amount_ngn or wallet.reserved_balance_usd < amount_usd:
            raise WalletReservationError("Insufficient reserved funds to release.")
            
        wallet.reserved_balance_ngn -= amount_ngn
        wallet.reserved_balance_usd -= amount_usd
        
        wallet.balance_ngn += amount_ngn
        wallet.balance_usd += amount_usd
        
        db.flush()
        
        EnterpriseMessageBus.publish(EnterpriseBusinessEvent(
            event_type="WalletRefunded",
            payload={"wallet_id": wallet_id, "amount_ngn": amount_ngn}
        ))

class CampaignExecutionService:
    """Orchestrates the Campaign -> Order -> Dispatch -> Audit lifecycle."""
    
    @staticmethod
    def dispatch_campaign(
        db: Session, 
        campaign_id: str, 
        service_id: str,
        quantity: int,
        unit_cost_ngn: float
    ) -> Order:
        """
        Validates campaign, reserves funds, selects provider via PAL, dispatches, and processes result.
        """
        start_time = time.time()
        
        campaign = db.query(Campaign).filter(Campaign.id == campaign_id).with_for_update().first()
        if not campaign:
            raise ValueError(f"Campaign {campaign_id} not found.")
            
        if campaign.status != "draft" and campaign.status != "validated":
            raise ValueError(f"Campaign {campaign_id} cannot be dispatched from status: {campaign.status}")
            
        total_cost_ngn = quantity * unit_cost_ngn
        wallet = db.query(Wallet).filter(Wallet.user_id == campaign.user_id).first()
        if not wallet:
            raise ValueError(f"Wallet for user {campaign.user_id} not found.")
            
        wallet_id = wallet.wallet_id
        balance_before = wallet.balance_ngn
        
        # 1. Reserve Funds
        try:
            reservation_ref = WalletReservationService.reserve_funds(db, wallet_id, total_cost_ngn, 0.0)
            campaign.status = "reserved"
            db.flush()
            EnterpriseMessageBus.publish(EnterpriseBusinessEvent(
                event_type="WalletReserved",
                correlation_id=campaign_id,
                payload={"wallet_id": wallet_id, "amount_ngn": total_cost_ngn, "ref": reservation_ref}
            ))
        except WalletReservationError as e:
            campaign.status = "failed"
            db.commit()
            EnterpriseMessageBus.publish(EnterpriseBusinessEvent(
                event_type="CampaignFailed",
                correlation_id=campaign_id,
                payload={"reason": str(e)}
            ))
            raise ValueError(f"Dispatch failed: {str(e)}")
            
        EnterpriseMessageBus.publish(EnterpriseBusinessEvent(
            event_type="CampaignCreated",
            correlation_id=campaign_id,
            payload={"service_id": service_id, "quantity": quantity, "user_id": campaign.user_id}
        ))
            
        # Create pending order immediately so EIPR can link it or we have an ID
        order_id = str(uuid.uuid4())
        order = Order(
            id=order_id,
            campaign_id=campaign_id,
            provider_name="EIPR_ROUTING", # Placeholder, updated below
            service_id=service_id,
            quantity=quantity,
            unit_cost=unit_cost_ngn,
            total_cost=total_cost_ngn,
            status="pending"
        )
        db.add(order)
        db.flush() 
        
        request_payload = {"service_id": service_id, "quantity": quantity, "target_url": campaign.target_url}
        response_payload = None
        result_status = "failed"
        provider_name = "EIPR_ROUTING"
        
        # 2. Dispatch via Enterprise Intelligent Provider Router (EIPR)
        try:
            response = EnterpriseIntelligentProviderRouter.dispatch_order(
                db=db,
                campaign_id=campaign_id,
                service_id=service_id,
                quantity=quantity,
                target_url=campaign.target_url,
                selling_price_usd=unit_cost_ngn, # Assumption: unit_cost is the selling price
                customer_id=campaign.user_id
            )
            
            # EIPR accepted and found a route
            # Note: We must fetch the decision to know the final provider if needed, 
            # but response.raw_response or we can just leave it to EIPR's decision log.
            # We'll update the order status
            order.provider_order_id = response.provider_order_id
            order.status = response.status
            # Update the provider name in order based on EIPR decision (querying the decision isn't strictly necessary if EIPR returns the provider, but EIPR returns response. We can extract it or let EIPR update it. For now, EIPR creates a DecisionRecord, we will just say EIPR_ROUTED)
            campaign.status = "active"
            result_status = "success"
            response_payload = response.raw_response
            
            # Commit the funds since it's actively processing
            WalletReservationService.commit_funds(db, wallet_id, total_cost_ngn, 0.0, reference=f"ORDER-{order_id}")
            
        except Exception as e:
            logger.exception("Unexpected error during EIPR dispatch")
            response_payload = {"error": str(e)}
            
            order.status = "error"
            campaign.status = "failed"
            
            # Release the funds back to user
            WalletReservationService.release_funds(db, wallet_id, total_cost_ngn, 0.0)
            
            EnterpriseMessageBus.publish(EnterpriseBusinessEvent(
                event_type="CampaignFailed",
                correlation_id=campaign_id,
                payload={"reason": str(e)}
            ))
            
        # 3. Create Execution Audit
        execution_time_ms = (time.time() - start_time) * 1000
        audit = ExecutionAudit(
            id=str(uuid.uuid4()),
            user_id=campaign.user_id,
            wallet_id=wallet_id,
            order_id=order_id,
            campaign_id=campaign_id,
            action="dispatch",
            provider=provider_name,
            request_payload=request_payload,
            response_payload=response_payload,
            balance_before=balance_before,
            reserved_amount=total_cost_ngn,
            balance_after=wallet.balance_ngn,
            execution_time_ms=execution_time_ms,
            result_status=result_status
        )
        db.add(audit)
        db.commit()
        
        return order
