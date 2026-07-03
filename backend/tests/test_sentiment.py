import pytest
import asyncio
from backend.ai.sentiment import ComplaintSentimentAnalyzer

@pytest.mark.asyncio
async def test_sentiment_analyzer_negative():
    analyzer = ComplaintSentimentAnalyzer()
    result = await analyzer.analyze("Angry user", "I am furious, this is unacceptable!")
    
    assert result is not None
    assert result.sentiment == "Negative"
    assert result.urgency_score > 80.0
    assert result.confidence > 0.9

@pytest.mark.asyncio
async def test_sentiment_analyzer_positive():
    analyzer = ComplaintSentimentAnalyzer()
    result = await analyzer.analyze("Fixed", "Thank you, please close this.")
    
    assert result is not None
    assert result.sentiment == "Positive"
    assert result.urgency_score < 30.0
    assert result.confidence > 0.8
