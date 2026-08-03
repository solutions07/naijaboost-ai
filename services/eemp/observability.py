class ExtensionObservability:
    """
    EEMP Module 8: Extension Observability
    Tracks resource consumption (CPU/RAM) and error rates of extensions.
    """
    
    @staticmethod
    def report_resource_breach(extension_id: str, resource: str, value: float) -> None:
        """
        Invoked by the platform when an extension uses too much CPU or Memory,
        potentially triggering a sandbox kill.
        """
        # Triggers alerts to the Platform Admins and Publisher
        print(f"ALERT: Extension {extension_id} breached {resource} limits ({value}). Sandbox reset initiated.")
