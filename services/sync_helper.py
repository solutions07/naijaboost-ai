import uuid
import logging
from models import User, Wallet
from services.identity_reconciliation import IdentityResolutionService, ReconciliationService

logger = logging.getLogger(__name__)

def ensure_local_user_synced(user_id: str, email: str, db):
    """
    Ensure the user and their wallet exist in the local database.
    This acts as a Just-In-Time (JIT) provisioning hook and handles Identity Reconciliation.
    """
    # Guard against empty user_id
    if not user_id:
        return

    resolution = IdentityResolutionService.resolve_identity(db, user_id, email)
    status = resolution.get("status")

    if status == "already_reconciled":
        # Do nothing, user is completely fine
        return
        
    elif status == "requires_reconciliation":
        legacy_user = resolution["legacy_user"]
        logger.info(f"JIT Sync: Identity fragmentation detected for {email}. Attempting reconciliation...")
        success = ReconciliationService.execute_clone_and_swap(db, legacy_user, user_id)
        if success:
            logger.info(f"JIT Sync: Successfully reconciled and restored wallet access for {email}")
        else:
            logger.error(f"JIT Sync: Reconciliation failed for {email}")
            
    elif status == "new_user":
        logger.info(f"JIT Sync: Local user {user_id} not found. Creating...")
        new_user = User(
            id=user_id,
            email=email or f"{user_id}@placeholder.com",
            password_hash="[OAUTH_OR_ADMIN_PROVISIONED]",
            role="customer"
        )
        db.add(new_user)
        
        wallet_id = f"WLT-{uuid.uuid4().hex[:8].upper()}"
        new_wallet = Wallet(wallet_id=wallet_id, user_id=user_id)
        db.add(new_wallet)
        
        try:
            db.commit()
            logger.info(f"JIT Sync: Successfully created user and wallet for {user_id}")
        except Exception as e:
            db.rollback()
            logger.error(f"JIT Sync Error: {e}")
            
    elif status == "conflict":
        logger.error(f"JIT Sync: Conflict detected for {email}. Manual review required. Ignoring JIT.")
        return
