from abc import ABC, abstractmethod
from typing import Dict, Any

class BaseConnector(ABC):
    """
    EIAP Module 3: Connector Framework
    The provider-agnostic base class that all external integrations must implement.
    """
    
    def __init__(self, connector_id: str, config: Dict[str, Any]):
        self.connector_id = connector_id
        self.config = config
        
    @abstractmethod
    def authenticate(self) -> bool:
        """Resolves authentication (OAuth, Bearer, etc.) using EIAP Governance Secrets."""
        pass
        
    @abstractmethod
    def health_check(self) -> Dict[str, Any]:
        """Pings the external service to ensure it is reachable."""
        pass
        
    @abstractmethod
    def execute(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Executes the specific connector action."""
        pass
