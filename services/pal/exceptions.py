from typing import Any, Optional, Dict

class StandardizedProviderError(Exception):
    """Base exception for all standardized PAL errors."""
    def __init__(self, message: str, provider_name: str, raw_error: Optional[Dict[str, Any]] = None):
        super().__init__(message)
        self.message = message
        self.provider_name = provider_name
        self.raw_error = raw_error or {}

class ProviderAuthenticationError(StandardizedProviderError):
    """Raised when the provider rejects our API keys."""
    pass

class ProviderInsufficientFundsError(StandardizedProviderError):
    """Raised when the vendor wallet is empty."""
    pass

class ProviderValidationError(StandardizedProviderError):
    """Raised when the provider rejects the link or quantity."""
    pass

class ProviderNetworkError(StandardizedProviderError):
    """Raised for timeouts or 502s."""
    pass

class ProviderRateLimitError(StandardizedProviderError):
    """Raised for 429 Too Many Requests."""
    pass

class ProviderRegistryError(Exception):
    """Raised when the registry cannot satisfy a request (e.g., no active providers)."""
    pass
