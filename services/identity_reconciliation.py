import logging
from sqlalchemy.orm import Session
from models import User, Wallet

logger = logging.getLogger(__name__)

class IdentityResolutionService:
    @staticmethod
    def resolve_identity(db: Session, supabase_uuid: str, email: str) -> dict:
        """
        Determines if reconciliation is required and safe.
        Returns a dict with 'status' and 'legacy_user' if applicable.
        """
        if not supabase_uuid or not email:
            return {"status": "error", "message": "Missing uuid or email"}

        # 1. Check if the UUID is already registered (Idempotency)
        existing_uuid_user = db.query(User).filter(User.id == supabase_uuid).first()
        if existing_uuid_user:
            return {"status": "already_reconciled", "user": existing_uuid_user}

        # 2. Check if a legacy user exists with the same email
        legacy_users = db.query(User).filter(User.email == email).all()
        if not legacy_users:
            return {"status": "new_user"}

        if len(legacy_users) > 1:
            logger.error(f"IdentityResolutionService: Multiple users found for email {email}. Manual review required.")
            return {"status": "conflict", "message": "Multiple legacy users found"}

        legacy_user = legacy_users[0]
        return {"status": "requires_reconciliation", "legacy_user": legacy_user}


class ReconciliationService:
    @staticmethod
    def execute_clone_and_swap(db: Session, legacy_user: User, supabase_uuid: str) -> bool:
        """
        Safely migrates a legacy user to the new supabase_uuid while keeping wallet relationships intact.
        Guarantees referential integrity without requiring schema migrations.
        """
        legacy_id = legacy_user.id
        email = legacy_user.email

        try:
            # 1. Free up the email by appending a temporary placeholder
            temp_email = f"merged_{legacy_id}_{email}"
            legacy_user.email = temp_email
            db.flush()

            # 2. Create the new user with the Supabase UUID and original email
            new_user = User(
                id=supabase_uuid,
                email=email,
                password_hash=legacy_user.password_hash,
                role=legacy_user.role,
                customer_id=legacy_user.customer_id,
                audit_id=legacy_user.audit_id,
                referral_code=legacy_user.referral_code,
                created_at=legacy_user.created_at
            )
            db.add(new_user)
            db.flush()

            # 3. Migrate the wallet pointer
            wallet = db.query(Wallet).filter(Wallet.user_id == legacy_id).first()
            if wallet:
                wallet.user_id = supabase_uuid
            
            db.flush()

            # 4. Remove the legacy user record
            db.delete(legacy_user)

            # 5. Commit transaction
            db.commit()
            
            # Audit log
            logger.info(f"ReconciliationService: Successfully reconciled legacy user {legacy_id} -> {supabase_uuid} for email {email}")
            return True
            
        except Exception as e:
            db.rollback()
            logger.error(f"ReconciliationService Error during clone & swap for {email}: {str(e)}")
            return False
