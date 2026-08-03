from pydantic import BaseModel, Field
from typing import Dict, Any, Optional
from datetime import datetime

class EnterpriseEvent(BaseModel):
    """The Universal Event Format for NaijaBoost AI"""
    event_id: str = Field(..., description="Idempotency key or unique event ID")
    provider: str = Field(..., description="Originating provider (e.g. 'godsmm', 'paystack')")
    event_type: str = Field(..., description="Normalized event type (e.g. 'order_completed', 'payment_success')")
    
    # Payload identification
    provider_event_id: Optional[str] = None
    order_id: Optional[str] = None
    campaign_id: Optional[str] = None
    customer_id: Optional[str] = None
    wallet_id: Optional[str] = None
    
    # State tracking
    status: str = Field(..., description="Normalized status")
    
    # Raw & Normalized data
    payload: Dict[str, Any] = Field(default_factory=dict, description="Raw provider payload")
    normalized_data: Dict[str, Any] = Field(default_factory=dict, description="Extracted standard fields (remains, charge, etc.)")
    
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    idempotency_key: str = Field(..., description="Derived hash to prevent duplicate processing")
