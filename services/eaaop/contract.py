from typing import Dict, Any

class AgentCapabilityContract:
    """
    EAAOP Module 3: Agent Capability Contract (ACC)
    Validates the declarative capabilities and requirements of an Agent.
    """
    
    REQUIRED_KEYS = [
        "agent_id", "version", "supported_tasks", "required_tools", 
        "required_permissions", "input_schema", "output_schema"
    ]
    
    @staticmethod
    def validate_contract(contract_payload: Dict[str, Any]) -> bool:
        """Ensures the agent is structurally sound before it can be registered."""
        for key in AgentCapabilityContract.REQUIRED_KEYS:
            if key not in contract_payload:
                raise ValueError(f"Invalid ACC: Missing required key '{key}'")
                
        if not isinstance(contract_payload["required_tools"], list):
            raise ValueError("Required tools must be a list.")
            
        return True
