class ModelManagement:
    """
    EADP Module 6: Model Management
    Provides abstraction over AI providers (OpenAI, Anthropic, Gemini, local LLMs)
    and manages prompt registries.
    """
    
    REGISTRY = {
        "ProviderSelection": {
            "model_version": "gemini-1.5-pro",
            "provider": "google",
            "prompt_version": "v1.2",
            "is_active": True
        },
        "CustomerRiskDetection": {
            "model_version": "gpt-4o-mini",
            "provider": "openai",
            "prompt_version": "v2.0",
            "is_active": True
        }
    }
    
    @staticmethod
    def get_model_config(recommendation_type: str) -> dict:
        """
        Retrieves the approved model configuration for a specific task.
        """
        return ModelManagement.REGISTRY.get(recommendation_type, {
            "model_version": "default-fallback-model",
            "provider": "internal",
            "prompt_version": "v1.0",
            "is_active": False
        })
