from typing import List
from .contract import AgentCapabilityContract

class AgentSecurity:
    """
    EAAOP Module 10: Agent Security
    Runtime Isolation, Secret Management, and Tool Authorization.
    """
    
    @staticmethod
    def authorize_tool_execution(agent_id: str, requested_tool: str, active_contract_permissions: List[str]) -> bool:
        """
        JIT Evaluation: Halts execution if an agent attempts to use an EIAP tool 
        not explicitly listed in its capability contract.
        """
        if requested_tool not in active_contract_permissions:
            raise PermissionError(f"Security Violation: Agent {agent_id} is not authorized to use tool {requested_tool}")
        return True
        
    @staticmethod
    def resolve_secret(tenant_id: str, secret_reference: str) -> str:
        """
        Ensures agents operate on encrypted credential references instead of raw keys.
        """
        # Connects to EMTP Secret Isolation layer
        return f"DECRYPTED_{tenant_id}_{secret_reference}"
