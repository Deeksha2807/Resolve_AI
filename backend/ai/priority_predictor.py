import logging
from backend.ai.providers.factory import get_ai_provider
from backend.ai.models import PriorityResult
from backend.ai.utils import log_ai_execution
from backend.config.settings import settings

logger = logging.getLogger(__name__)

class ComplaintPriorityPredictor:
    def __init__(self):
        self.provider = get_ai_provider()

    @log_ai_execution("priority_prediction")
    async def _do_predict(self, complaint_data: dict) -> tuple[dict, float]:
        levels = [l.strip() for l in settings.AI_PRIORITY_LEVELS.split(",") if l.strip()]
        result = await self.provider.predict_priority(complaint_data, levels)
        return result

    async def predict(self, complaint) -> PriorityResult | None:
        try:
            # Package the available data into a dict
            complaint_data = {
                "title": complaint.title,
                "description": complaint.description,
                "category": complaint.predicted_category or complaint.category,
                "summary": complaint.summary,
                "sentiment": complaint.sentiment,
                "urgency_score": complaint.urgency_score
            }
            
            result_dict, processing_time = await self._do_predict(complaint_data)
            
            return PriorityResult(
                predicted_priority=result_dict.get("predicted_priority", "P3 - Normal"),
                priority_score=result_dict.get("priority_score", 50.0),
                confidence=result_dict.get("confidence", 1.0),
                reason=result_dict.get("reason", "Default fallback"),
                provider=self.provider.provider_name,
                model_name=self.provider.model_name,
                processing_time=processing_time
            )
        except Exception as e:
            logger.error(f"Priority prediction failed: {e}")
            return None
