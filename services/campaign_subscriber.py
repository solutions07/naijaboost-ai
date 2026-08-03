import logging
from sqlalchemy.orm import Session
from models import Order, Campaign, Wallet
from services.bus import EnterpriseBusinessEvent, EnterpriseMessageBus
from services.campaign_execution import WalletReservationService
from services.eipr.learning import EIPRLearningEngine

logger = logging.getLogger(__name__)

class CampaignEventSubscriber:
    """Listens to EnterpriseEvents published by the EEG and settles the database state."""
    
    @staticmethod
    def handle_enterprise_event(db: Session, event: EnterpriseBusinessEvent) -> None:
        """
        Process the standardized internal business event.
        We expect `event_type` to be 'ProviderWebhook' or similar, but since we are normalizing,
        the EEG currently publishes 'EnterpriseEvent' directly. We need to adapt the EEG output 
        to trigger this.
        """
        if event.event_type not in ("order_completed", "order_failed", "partial_completion", "order_processing"):
            return
            
        payload = event.payload
        internal_order_id = payload.get("order_id")
        provider_name = payload.get("provider")
        
        if not internal_order_id:
            logger.warning(f"[Subscriber] Missing order_id in event {event.event_id}")
            return
            
        order = db.query(Order).filter(Order.id == internal_order_id).with_for_update().first()
        if not order:
            logger.error(f"[Subscriber] Order {internal_order_id} not found.")
            return
            
        campaign = db.query(Campaign).filter(Campaign.id == order.campaign_id).with_for_update().first()
        if not campaign:
            return
            
        wallet = db.query(Wallet).filter(Wallet.user_id == campaign.user_id).first()
        wallet_id = wallet.wallet_id if wallet else None
        
        total_cost = order.total_cost
        
        if event.event_type == "order_completed":
            order.status = "completed"
            campaign.status = "completed"
            
            EnterpriseMessageBus.publish(EnterpriseBusinessEvent(
                event_type="ProviderCompleted",
                correlation_id=campaign.id,
                payload={"order_id": order.id, "provider": provider_name}
            ))
            
            EnterpriseMessageBus.publish(EnterpriseBusinessEvent(
                event_type="CampaignCompleted",
                correlation_id=campaign.id,
                payload={"order_id": order.id}
            ))
            
            # Log Analytics
            EIPRLearningEngine.log_execution_result(
                db, campaign.id, order.service_id, provider_name, "success", 0.0 # profit margin would be fetched from decision record
            )
            
        elif event.event_type == "order_failed":
            order.status = "failed"
            campaign.status = "failed"
            
            # If the funds were already committed during dispatch (active state), we need to do a refund.
            # In Phase 11.5, we committed funds upon successful EIPR dispatch.
            if wallet_id:
                wallet = db.query(Wallet).filter(Wallet.wallet_id == wallet_id).with_for_update().first()
                wallet.balance_ngn += total_cost
                db.flush()
                EnterpriseMessageBus.publish(EnterpriseBusinessEvent(
                    event_type="WalletRefunded",
                    correlation_id=campaign.id,
                    payload={"wallet_id": wallet_id, "amount_ngn": total_cost}
                ))
            
            EnterpriseMessageBus.publish(EnterpriseBusinessEvent(
                event_type="CampaignFailed",
                correlation_id=campaign.id,
                payload={"order_id": order.id, "reason": "Provider failed order"}
            ))
            
            EIPRLearningEngine.log_execution_result(db, campaign.id, order.service_id, provider_name, "failed", 0.0)
            
        elif event.event_type == "partial_completion":
            order.status = "partial"
            campaign.status = "completed" # Campaign is technically done
            
            # Refund the unfulfilled amount
            remains = float(payload.get("normalized_data", {}).get("remains", 0))
            if remains > 0 and order.quantity > 0:
                refund_ratio = remains / order.quantity
                refund_amount = total_cost * refund_ratio
                
                if wallet_id:
                    wallet = db.query(Wallet).filter(Wallet.wallet_id == wallet_id).with_for_update().first()
                    wallet.balance_ngn += refund_amount
                    db.flush()
                    EnterpriseMessageBus.publish(EnterpriseBusinessEvent(
                        event_type="WalletRefunded",
                        correlation_id=campaign.id,
                        payload={"wallet_id": wallet_id, "amount_ngn": refund_amount, "reason": "partial_completion"}
                    ))
            
            EIPRLearningEngine.log_execution_result(db, campaign.id, order.service_id, provider_name, "partial", 0.0)
            
        db.commit()
