from abc import ABC, abstractmethod
from typing import List, Dict, Any

class CatalogSynchronizerInterface(ABC):
    """
    Interface for synchronizing external provider catalogs with the internal EIPR pricing database.
    Execution and cron scheduling is deferred to Phase 11.5+.
    """

    @abstractmethod
    def fetch_remote_services(self, provider_name: str) -> List[Dict[str, Any]]:
        """Fetch the raw service catalog from the provider."""
        pass

    @abstractmethod
    def detect_price_changes(self, provider_name: str, remote_catalog: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Compare remote prices to local DB to detect unit cost changes."""
        pass

    @abstractmethod
    def detect_new_services(self, provider_name: str, remote_catalog: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Identify newly added services not present in the local EIPR DB."""
        pass

    @abstractmethod
    def detect_removed_services(self, provider_name: str, remote_catalog: List[Dict[str, Any]]) -> List[str]:
        """Identify services removed by the provider."""
        pass

    @abstractmethod
    def generate_sync_report(self, provider_name: str) -> Dict[str, Any]:
        """Runs a full sync workflow and generates an audit report of changes."""
        pass
