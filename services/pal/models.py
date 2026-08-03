from pydantic import BaseModel
from typing import Optional, Any, Dict, List

class ProviderCapability(BaseModel):
    """Metadata describing a provider's capabilities for dynamic discovery."""
    provider_name: str
    supported_services: List[str]
    supported_operations: List[str]
    maximum_order_size: int
    minimum_order_size: int
    rate_limits_per_minute: int
    supports_webhooks: bool
    supports_batch: bool
    estimated_processing_time_ms: int
    maintenance_status: bool = False

class NormalizedOrderRequest(BaseModel):
    """Universal payload format that PAL sends to a ProviderInterface."""
    campaign_id: str
    target_url: str
    service_id: str
    quantity: int
    idempotency_key: str
    additional_params: Dict[str, Any] = {}

class NormalizedOrderResponse(BaseModel):
    """Universal response format that ProviderInterface returns to PAL."""
    provider_order_id: str
    status: str  # e.g., 'accepted', 'processing', 'rejected'
    cost_deducted: float
    raw_response: Dict[str, Any]

class NormalizedStatusResponse(BaseModel):
    """Universal response for checking order status."""
    provider_order_id: str
    status: str
    remains: int
    start_count: int
    raw_response: Dict[str, Any]
