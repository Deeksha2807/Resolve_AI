import pytest
import asyncio
from backend.ai.duplicate_detector import DuplicateDetector

@pytest.mark.asyncio
async def test_duplicate_detector_embedding():
    detector = DuplicateDetector()
    embedding = await detector.generate_embedding("Test Title", "Test description")
    
    # Check that embedding is generated and has dimensions (768 for mock)
    assert embedding is not None
    assert isinstance(embedding, list)
    assert len(embedding) == 768
    
    # Check normalization
    import math
    norm = math.sqrt(sum(v*v for v in embedding))
    assert math.isclose(norm, 1.0, rel_tol=1e-5)
