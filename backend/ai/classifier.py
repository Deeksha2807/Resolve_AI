import logging
import time
from backend.ai.models import ClassificationResult
from backend.ai.utils import get_categories, log_ai_execution
from backend.ai.providers.factory import get_ai_provider

logger = logging.getLogger(__name__)

class ComplaintClassifier:
    def __init__(self):
        self.provider = get_ai_provider()

    @log_ai_execution("classifier")
    async def _do_classify(self, title: str, description: str) -> tuple[str, float]:
        categories = get_categories()
        text = f"Title: {title}\nDescription: {description}"
        return await self.provider.classify_text(text, categories)

    async def classify(self, title: str, description: str) -> ClassificationResult:
        (predicted_category, confidence), processing_time = await self._do_classify(title, description)
        
        return ClassificationResult(
            predicted_category=predicted_category,
            confidence_score=confidence,
            provider=self.provider.provider_name,
            model_name=self.provider.model_name,
            processing_time=processing_time
        )
