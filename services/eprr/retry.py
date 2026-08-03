import time
import random
from typing import Callable
from functools import wraps
import logging

class EnterpriseRetryStrategy:
    """
    EPRR Module 2: Enterprise Retry Strategy
    Standardized Exponential Backoff with Jitter for transient errors.
    """
    
    @staticmethod
    def with_exponential_backoff(max_retries: int = 3, base_delay_sec: float = 1.0, max_delay_sec: float = 10.0):
        """
        Decorator providing exponential backoff with full jitter.
        """
        def decorator(func: Callable):
            @wraps(func)
            def wrapper(*args, **kwargs):
                retries = 0
                while True:
                    try:
                        return func(*args, **kwargs)
                    except Exception as e:
                        retries += 1
                        if retries > max_retries:
                            logging.error(f"Function {func.__name__} failed after {max_retries} retries: {str(e)}")
                            raise e
                            
                        # Exponential backoff with jitter
                        delay = min(max_delay_sec, base_delay_sec * (2 ** (retries - 1)))
                        jittered_delay = random.uniform(0, delay)
                        time.sleep(jittered_delay)
            return wrapper
        return decorator
