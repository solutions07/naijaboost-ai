import hashlib
import time
import hmac
from typing import Dict, Any, Optional

class EEGSecurityInterceptor:
    """Security validations for the Enterprise Event Gateway"""

    @staticmethod
    def validate_timestamp(timestamp_str: Optional[str], drift_window_seconds: int = 300) -> bool:
        """
        Validates that a provided timestamp is within the acceptable drift window to prevent replay attacks.
        If no timestamp is provided, returns True (since many SMM providers don't send one).
        """
        if not timestamp_str:
            return True
        try:
            # Assume UNIX timestamp or simple ISO parseable
            ts = float(timestamp_str)
            now = time.time()
            return abs(now - ts) <= drift_window_seconds
        except ValueError:
            return False

    @staticmethod
    def verify_signature(secret: str, payload_body: str, signature: str) -> bool:
        """
        Validates the HMAC-SHA256 signature of the payload using the provider's webhook secret.
        """
        if not secret or not signature:
            return False
        
        expected_mac = hmac.new(
            secret.encode('utf-8'),
            payload_body.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        
        return hmac.compare_digest(expected_mac, signature)

    @staticmethod
    def generate_idempotency_key(provider: str, provider_event_id: Optional[str], payload: Dict[str, Any]) -> str:
        """
        Generates a deterministic idempotency key for duplicate detection.
        If the provider supplies a unique event ID, we use it. 
        Otherwise, we hash the provider name, order ID, and status.
        """
        if provider_event_id:
            return f"EEG-IDMP-{provider}-{provider_event_id}"
            
        # Fallback to deterministic hash of state changes
        # E.g. godsmm-12345-completed
        order_id = str(payload.get('order', payload.get('order_id', 'unknown')))
        status = str(payload.get('status', 'unknown'))
        
        raw_key = f"{provider}-{order_id}-{status}"
        key_hash = hashlib.sha256(raw_key.encode('utf-8')).hexdigest()[:16]
        
        return f"EEG-IDMP-{key_hash}"
