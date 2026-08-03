from sqlalchemy.orm import Session
from typing import Dict, Any, List

from .registry import EnterpriseAgentRegistry
from .orchestrator import AIAgentOrchestrator
from .contract import AgentCapabilityContract
from .memory import AgentMemoryContext
from .governance import AgentGovernance
from .communication import AgentCommunicationBus
from .model_governance import AIModelGovernance
from .observability import AgentObservability
from .marketplace import AgentMarketplace
from .security import AgentSecurity
from .eapre import EnterpriseAgentPlanningReasoningEngine
from .eakg import EnterpriseAgentKnowledgeGovernance

class EAAOP_API:
    """
    EAAOP API
    RESTful boundary for the Enterprise AI Agent Orchestration Platform.
    """
    
    @staticmethod
    def launch_agent_workflow(db: Session, tenant_id: str, prompt: str) -> Dict[str, Any]:
        """Orchestrates an end-to-end agent workflow."""
        
        # 1. Orchestrator picks an agent
        agent_id = AIAgentOrchestrator.route_task(prompt)
        
        # 2. Plan the execution
        plan = EnterpriseAgentPlanningReasoningEngine.generate_plan(prompt, available_tools=["search", "db"])
        
        # 3. Log the action
        AgentGovernance.log_agent_action(db, tenant_id, agent_id, "WORKFLOW_START", f"Plan: {plan['plan_id']}")
        
        # 4. Return
        return {
            "status": "RUNNING",
            "agent_id": agent_id,
            "plan_id": plan["plan_id"]
        }
