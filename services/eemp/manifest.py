from typing import Dict, Any, List

class ExtensionCapabilityManifest:
    """
    EEMP Module 3: Extension Capability Manifest
    Validates the declarative structure of a third-party extension.
    """
    
    REQUIRED_KEYS = ["id", "version", "publisher_id", "permissions", "hooks", "signature"]
    
    @staticmethod
    def validate_manifest(manifest_payload: Dict[str, Any]) -> bool:
        """Parses and strictly validates the extension's declaration."""
        for key in ExtensionCapabilityManifest.REQUIRED_KEYS:
            if key not in manifest_payload:
                raise ValueError(f"Invalid Manifest: Missing required key '{key}'")
                
        # Validate permissions format
        if not isinstance(manifest_payload["permissions"], list):
            raise ValueError("Permissions must be a list of declarative strings.")
            
        # Verify digital signature (Mock)
        if not manifest_payload.get("signature", "").startswith("SIG-"):
            raise PermissionError("Invalid cryptographic signature on Extension Manifest.")
            
        return True
