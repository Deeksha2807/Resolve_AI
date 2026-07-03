from backend.config.settings import settings
from backend.ai.providers.base import BaseAIProvider
from backend.ai.providers.mock_provider import MockProvider
from backend.ai.providers.gemini_provider import GeminiProvider

def get_ai_provider() -> BaseAIProvider:
    provider = settings.AI_PROVIDER.lower()
    if provider == "gemini":
        return GeminiProvider()
    # Expand here for "openai" or "huggingface" in the future
    return MockProvider()
