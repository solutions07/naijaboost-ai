class EnterpriseOperationsCatalog:
    """
    EDOEP Module 10: Enterprise Operations Catalog
    Centralized registry for discovering and deploying approved execution templates.
    """
    
    @staticmethod
    def get_execution_templates() -> list:
        """Retrieves a list of standard BPMN-compatible operational templates."""
        return [
            {"template_id": "TPL-ONBOARD", "name": "Employee Onboarding Workflow"},
            {"template_id": "TPL-PAYMENT", "name": "Vendor Payment Workflow"}
        ]
