import pytest
import asyncio
from backend.ai.classifier import MockClassifier, HuggingFaceClassifier, get_classifier
from backend.ai.models import ClassificationResult

@pytest.mark.asyncio
async def test_mock_classifier():
    classifier = MockClassifier()
    result = await classifier.classify("Wifi is down", "The internet in building A is not working")
    assert isinstance(result, ClassificationResult)
    assert result.predicted_category == "Network"
    assert result.confidence_score > 0.0
    assert result.provider == "mock"

@pytest.mark.asyncio
async def test_fallback_other():
    classifier = MockClassifier()
    # Random text should still return a valid result
    result = await classifier.classify("Random issue", "Something broke")
    assert result.predicted_category in ["Network", "Electrical", "Plumbing", "Infrastructure", "Software", "Hardware", "Security", "Cleaning", "Other"]
