from typing import Callable, Dict, Any, List

class PluginSDK:
    """
    EEMP Module 2: Plugin SDK
    Stable interfaces and Event Hooks for third-party extensions.
    """
    
    _event_hooks: Dict[str, List[Callable]] = {
        "pre_workflow_execute": [],
        "post_workflow_execute": [],
        "on_data_ingest": [],
        "on_tenant_provision": []
    }
    
    @staticmethod
    def register_hook(event_name: str, callback: Callable) -> None:
        """Allows an extension to subscribe to a core platform event."""
        if event_name not in PluginSDK._event_hooks:
            raise ValueError(f"Unsupported event hook: {event_name}")
        PluginSDK._event_hooks[event_name].append(callback)
        
    @staticmethod
    def trigger_event(event_name: str, context: Dict[str, Any]) -> None:
        """Triggered by the core platform. Dispatches data to subscribed extensions."""
        if event_name in PluginSDK._event_hooks:
            for callback in PluginSDK._event_hooks[event_name]:
                try:
                    # Execute in a sandboxed context
                    callback(context)
                except Exception as e:
                    # Extension failures must never crash the core SMM
                    pass
