from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class ProviderMetrics(BaseModel):
    provider_name: str
    supported_services: List[str]
    unit_cost_usd: float
    historical_success_rate: float = Field(default=0.95, description="0.0 to 1.0")
    average_completion_ms: int = Field(default=300000)
    health_status: bool = Field(default=True)
    webhook_reliability: float = Field(default=0.99)
    retry_rate: float = Field(default=0.01)

class EIPRRoute(BaseModel):
    provider_name: str
    heuristic_score: float
    expected_margin: float
    decision_reason: str

class RoutingPolicy(BaseModel):
    policy_name: str = "balanced" # balanced, max_profit, highest_reliability, fastest_delivery
    profit_weight: float = 0.4
    reliability_weight: float = 0.3
    speed_weight: float = 0.15
    health_weight: float = 0.15
    minimum_margin_threshold: float = 0.20 # 20%
