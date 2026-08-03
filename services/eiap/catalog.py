from typing import List, Dict, Any

class IntegrationCatalog:
    """
    EIAP Module 7: Integration Catalog
    Maintains the static metadata for all possible enterprise integrations.
    """
    
    CATALOG = {
        "SFDC-01": {
            "name": "Salesforce CRM Sync",
            "purpose": "Syncs completed High-Tier campaigns into CRM",
            "version": "v1.0",
            "authentication_method": "OAuth2",
            "owner": "Sales Ops",
            "status": "Production",
            "dependencies": ["Network: Egress"]
        },
        "SLACK-01": {
            "name": "Slack Enterprise Alerts",
            "purpose": "Pushes critical OMP alerts into Slack channels",
            "version": "v2.1",
            "authentication_method": "Bearer Token",
            "owner": "DevOps",
            "status": "Production",
            "dependencies": []
        }
    }
    
    @staticmethod
    def get_catalog() -> Dict[str, Any]:
        return IntegrationCatalog.CATALOG
