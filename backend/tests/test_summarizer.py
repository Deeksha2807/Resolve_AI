import pytest
from backend.ai.summarizer import ComplaintSummarizer
from backend.ai.classifier import ComplaintClassifier

@pytest.mark.asyncio
async def test_summarizer_mock():
    summarizer = ComplaintSummarizer()
    summary = await summarizer.summarize("Title here", "Description here")
    assert summary is not None
    assert "User reported an issue" in summary

@pytest.mark.asyncio
async def test_classifier_mock():
    classifier = ComplaintClassifier()
    result = await classifier.classify("Wifi is down", "No internet connection.")
    assert result is not None
    assert result.predicted_category == "Network"
    assert result.confidence_score == 0.95
    assert result.provider == "mock"
