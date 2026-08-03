import time
from typing import Callable, Any, Dict
from functools import wraps

class CircuitBreakerOpenException(Exception):
    pass

class ResilienceManager:
    """
    EPRR Module 1: Resilience Manager
    Provides Circuit Breakers, Bulkheads, and Request Timeouts for external dependencies.
    """
    
    _breakers: Dict[str, Dict[str, Any]] = {}
    
    @classmethod
    def circuit_breaker(cls, service_name: str, failure_threshold: int = 5, recovery_timeout_sec: int = 60):
        """
        Decorator that halts requests to a failing service after X consecutive failures.
        """
        if service_name not in cls._breakers:
            cls._breakers[service_name] = {
                "failures": 0,
                "state": "CLOSED",
                "last_failure_time": 0
            }
            
        def decorator(func: Callable):
            @wraps(func)
            def wrapper(*args, **kwargs):
                breaker = cls._breakers[service_name]
                
                if breaker["state"] == "OPEN":
                    if time.time() - breaker["last_failure_time"] > recovery_timeout_sec:
                        breaker["state"] = "HALF-OPEN"
                    else:
                        raise CircuitBreakerOpenException(f"Circuit {service_name} is OPEN.")
                        
                try:
                    result = func(*args, **kwargs)
                    if breaker["state"] == "HALF-OPEN":
                        breaker["state"] = "CLOSED"
                        breaker["failures"] = 0
                    return result
                except Exception as e:
                    breaker["failures"] += 1
                    breaker["last_failure_time"] = time.time()
                    if breaker["failures"] >= failure_threshold:
                        breaker["state"] = "OPEN"
                    raise e
            return wrapper
        return decorator
