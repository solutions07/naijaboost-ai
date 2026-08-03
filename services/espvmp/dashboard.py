class ExecutiveDashboard:
    """
    ESPVMP Module 8: Executive Dashboards
    C-Suite command center aggregating strategy, financial, and delivery health.
    """
    
    @staticmethod
    def get_strategic_scorecard() -> dict:
        """Retrieves top-level KPIs for enterprise leadership."""
        return {
            "portfolios_on_track": 8,
            "portfolios_at_risk": 2,
            "total_capex_deployed": 1500000.00,
            "realized_value": 1850000.00
        }
