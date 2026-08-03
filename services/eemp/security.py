from typing import List

class ExtensionSecurity:
    """
    EEMP Module 5: Extension Security
    Sandboxed Execution, Runtime Isolation, and JIT Permissions.
    """
    
    @staticmethod
    def validate_runtime_permission(extension_id: str, requested_api: str, manifest_permissions: List[str]) -> bool:
        """
        Just-In-Time evaluation. If an extension attempts to call an internal API 
        not explicitly granted in its manifest, the sandbox halts the thread.
        """
        if requested_api not in manifest_permissions:
            raise PermissionError(f"Extension {extension_id} attempted unauthorized API call: {requested_api}")
        return True
        
    @staticmethod
    def initialize_sandbox(extension_id: str) -> str:
        """
        Spins up an isolated gRPC/WASM container for the extension to run in, 
        ensuring memory leaks or crashes do not affect the main node.
        """
        # Mock logic
        return f"sandbox-{extension_id}-active"
