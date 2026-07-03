import logging
from datetime import datetime, timezone, timedelta
from backend.ai.providers.factory import get_ai_provider
from backend.ai.models import ResolutionResult
from backend.ai.utils import log_ai_execution

logger = logging.getLogger(__name__)

class ResolutionTimePredictor:
    def __init__(self):
        self.provider = get_ai_provider()

    @log_ai_execution("resolution_prediction")
    async def _do_predict(self, complaint_data: dict) -> tuple[dict, float]:
        result = await self.provider.predict_resolution_time(complaint_data)
        return result

    async def predict(self, complaint) -> ResolutionResult | None:
        try:
            complaint_data = {
                "title": complaint.title,
                "category": complaint.predicted_category or complaint.category,
                "priority": complaint.predicted_priority,
                "urgency_score": complaint.urgency_score,
                "sentiment": complaint.sentiment
            }
            
            result_dict, _ = await self._do_predict(complaint_data)
            
            est_hours = result_dict.get("estimated_resolution_time", 24.0)
            now = datetime.now(timezone.utc)
            est_completion = now + timedelta(hours=est_hours)
            
            return ResolutionResult(
                estimated_resolution_time=est_hours,
                estimated_completion=est_completion.isoformat(),
                confidence=result_dict.get("confidence", 0.8),
                reason=result_dict.get("reason", "Standard estimation rules applied.")
            )
        except Exception as e:
            logger.error(f"Resolution prediction failed: {e}")
            return None
