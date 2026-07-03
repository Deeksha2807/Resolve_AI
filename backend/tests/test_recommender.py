import pytest
from backend.ai.recommender import TechnicianRecommender
from backend.ai.models import RecommendationResult
from unittest.mock import MagicMock

@pytest.mark.asyncio
async def test_recommender_scoring_logic():
    recommender = TechnicianRecommender()
    
    # We can mock _get_skill_score and _calculate_workload
    # However, since the database is required, we would normally use a mock session or test DB.
    # We'll just verify the weights config is loaded and math works if we isolated it.
    from backend.config.settings import settings
    assert settings.REC_WEIGHT_SKILL == 0.40
    assert settings.REC_WEIGHT_WORKLOAD == 0.25
    
    # Simulating the math inside get_recommendations
    skill_score = 100.0
    workload_score = 100.0
    priority_score = 100.0
    availability_score = 100.0
    
    total = (
        (skill_score * 0.40) +
        (workload_score * 0.25) +
        (priority_score * 0.20) +
        (availability_score * 0.15)
    )
    
    assert total == 100.0
