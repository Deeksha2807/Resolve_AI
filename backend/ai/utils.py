import time
import logging
from typing import Callable, Any, Awaitable
from functools import wraps

logger = logging.getLogger(__name__)

def get_categories() -> list[str]:
    from backend.config.settings import settings
    return [c.strip() for c in settings.AI_CATEGORIES.split(",") if c.strip()]

def log_ai_execution(feature_name: str):
    def decorator(func: Callable[..., Awaitable[Any]]):
        @wraps(func)
        async def wrapper(self, *args, **kwargs):
            start_time = time.time()
            provider_name = getattr(self.provider, 'provider_name', 'unknown')
            model_name = getattr(self.provider, 'model_name', 'unknown')
            try:
                result = await func(self, *args, **kwargs)
                processing_time = time.time() - start_time
                logger.info(
                    f"AI {feature_name} succeeded. Provider: {provider_name}, "
                    f"Model: {model_name}, Time: {processing_time:.2f}s"
                )
                return result, processing_time
            except Exception as e:
                processing_time = time.time() - start_time
                logger.error(
                    f"AI {feature_name} failed. Provider: {provider_name}, "
                    f"Model: {model_name}, Time: {processing_time:.2f}s, Error: {str(e)}"
                )
                raise
        return wrapper
    return decorator
