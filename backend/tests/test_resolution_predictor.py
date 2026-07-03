import pytest
from backend.ai.resolution_predictor import ResolutionTimePredictor

class MockComplaint:
    def __init__(self, title, category, priority, urgency_score, sentiment):
        self.title = title
        self.predicted_category = category
        self.category = category
        self.predicted_priority = priority
        self.urgency_score = urgency_score
        self.sentiment = sentiment

@pytest.mark.asyncio
async def test_resolution_predictor():
    predictor = ResolutionTimePredictor()
    complaint = MockComplaint(
        title="Fire",
        category="Hardware",
        priority="P1 - Critical",
        urgency_score=95.0,
        sentiment="Negative"
    )
    result = await predictor.predict(complaint)
    
    assert result is not None
    assert result.estimated_resolution_time > 0
    assert result.estimated_completion is not None
    assert result.confidence > 0.5
