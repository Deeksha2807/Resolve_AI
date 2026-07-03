import logging
from backend.ai.providers.factory import get_ai_provider
from backend.ai.models import SentimentResult
from backend.ai.utils import log_ai_execution

logger = logging.getLogger(__name__)

class ComplaintSentimentAnalyzer:
    def __init__(self):
        self.provider = get_ai_provider()

    @log_ai_execution("sentiment")
    async def _do_analyze(self, title: str, description: str) -> tuple[dict, float]:
        text = f"Title: {title}\nDescription: {description}"
        result = await self.provider.analyze_sentiment(text)
        return result

    async def analyze(self, title: str, description: str) -> SentimentResult | None:
        try:
            result_dict, processing_time = await self._do_analyze(title, description)
            return SentimentResult(
                sentiment=result_dict.get("sentiment", "Neutral"),
                urgency_score=result_dict.get("urgency_score", 50.0),
                confidence=result_dict.get("confidence", 1.0),
                provider=self.provider.provider_name,
                model_name=self.provider.model_name,
                processing_time=processing_time
            )
        except Exception as e:
            logger.error(f"Sentiment analysis failed: {e}")
            return None
