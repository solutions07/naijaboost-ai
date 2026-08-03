class EnterprisePortfolioCatalog:
    """
    ESPVMP Module 10: Enterprise Portfolio Catalog
    Searchable library of all enterprise strategy and active programs.
    """
    
    @staticmethod
    def search_catalog(query: str) -> list:
        """Allows employees to lookup approved strategic documentation."""
        return [
            {"type": "STRATEGIC_OBJECTIVE", "name": "Cloud Native Transition 2027"},
            {"type": "PROJECT", "name": "Legacy DB Decommissioning"}
        ]
