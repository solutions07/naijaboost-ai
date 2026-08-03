from sqlalchemy.orm import Session
from typing import Dict, Any

from .strategy import EnterpriseStrategyManagement
from .portfolio import PortfolioManagement
from .governance import ProjectGovernance
from .investment import InvestmentManagement
from .value import ValueRealizationEngine
from .risk import EnterpriseRiskDependencyManager
from .resource_planning import ResourcePortfolioPlanning
from .dashboard import ExecutiveDashboard
from .observability import PortfolioObservability
from .catalog import EnterprisePortfolioCatalog
from .esie import EnterpriseStrategyIntelligenceEngine
from .ebraf import EnterpriseBenefitsRealizationAssuranceFramework

class ESPVMP_API:
    """
    ESPVMP API
    RESTful boundary for the Enterprise Strategic Portfolio & Value Management Platform.
    """
    
    @staticmethod
    def launch_strategic_initiative(db: Session, portfolio_id: str, objective_id: str, project_name: str, requested_budget: float, expected_roi: float) -> Dict[str, Any]:
        """
        Orchestrates the creation of a new strategic initiative, securing governance and funding pathways.
        """
        # 1. Register Project under Strategy
        proj_id = ProjectGovernance.register_project(db, portfolio_id, objective_id, project_name)
        
        # 2. Submit Initial Investment Request
        inv_id = InvestmentManagement.submit_investment_request(db, proj_id, requested_budget, expected_roi)
        
        # 3. Establish Baseline for Value Realization
        b_id = EnterpriseBenefitsRealizationAssuranceFramework.initialize_benefit_baseline(db, proj_id, expected_roi)
        
        return {
            "status": "INITIATIVE_LAUNCHED",
            "project_id": proj_id,
            "investment_request_id": inv_id,
            "benefit_baseline_id": b_id
        }
