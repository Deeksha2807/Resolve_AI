import pytest
import asyncio
from backend.ai.priority_predictor import ComplaintPriorityPredictor

class MockComplaint:
    def __init__(self, title, description, category, summary, sentiment, urgency_score):
        self.title = title
        self.description = description
        self.predicted_category = category
        self.category = category
        self.summary = summary
        self.sentiment = sentiment
        self.urgency_score = urgency_score

@pytest.mark.asyncio
async def test_priority_predictor_critical():
    predictor = ComplaintPriorityPredictor()
    complaint = MockComplaint(
        title="Fire in the server room",
        description="There is smoke coming from the main servers.",
        category="Hardware",
        summary="Server room on fire.",
        sentiment="Negative",
        urgency_score=95.0
    )
    result = await predictor.predict(complaint)
    
    assert result is not None
    assert result.predicted_priority == "P1 - Critical"
    assert result.priority_score == 95.0
    assert result.confidence > 0.8
    assert result.reason is not None

@pytest.mark.asyncio
async def test_priority_predictor_low():
    predictor = ComplaintPriorityPredictor()
    complaint = MockComplaint(
        title="Dust on the window",
        description="Can someone clean the window in room 101?",
        category="Cleaning",
        summary="Request for window cleaning.",
        sentiment="Neutral",
        urgency_score=15.0
    )
    result = await predictor.predict(complaint)
    
    assert result is not None
    assert result.predicted_priority == "P4 - Low"
    assert result.priority_score == 15.0
    assert result.confidence > 0.8
