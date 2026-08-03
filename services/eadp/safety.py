from typing import List

class AISafetyGovernance:
    """
    EADP Module 7: AI Safety & Governance
    Enforces Prompt Security and Sensitive Data Protection prior to Inference.
    """
    
    RESTRICTED_TOKENS = ["ssn", "password", "credit_card", "cvv", "auth_token"]
    
    @staticmethod
    def sanitize_context(context_data: dict) -> dict:
        """
        Strips highly sensitive keys from any payload before it is sent to an LLM.
        """
        sanitized = {}
        for key, value in context_data.items():
            if any(restricted in key.lower() for restricted in AISafetyGovernance.RESTRICTED_TOKENS):
                sanitized[key] = "[REDACTED BY EADP SAFETY ENGINE]"
            else:
                sanitized[key] = value
        return sanitized
        
    @staticmethod
    def verify_human_approval_controls(user_role: str) -> bool:
        """
        Verifies that the user attempting to accept a recommendation has the authority to do so.
        """
        allowed_roles = ["executive", "administrator", "operations_lead"]
        return user_role in allowed_roles
