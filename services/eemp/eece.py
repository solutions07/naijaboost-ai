from typing import Dict, Any

class EnterpriseExtensionCompatibilityEngine:
    """
    EEMP Module 11: Enterprise Extension Compatibility Engine (EECE)
    Validates if an extension version can safely run on the current core platform version.
    """
    
    @staticmethod
    def validate_compatibility(extension_manifest: Dict[str, Any], current_platform_version: str) -> Dict[str, Any]:
        """
        Evaluates the compatibility matrix declared by the extension against the active environment.
        """
        supported_versions = extension_manifest.get("supported_platform_versions", [])
        
        is_compatible = current_platform_version in supported_versions
        
        return {
            "compatible": is_compatible,
            "score": 100.0 if is_compatible else 0.0,
            "installation_decision": "ALLOW" if is_compatible else "BLOCK"
        }
