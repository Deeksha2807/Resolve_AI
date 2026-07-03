import pytest
from backend.ai.analytics_service import AnalyticsService

# In a real scenario we use an async test DB fixture, here we simulate testing logic
def test_analytics_service_structure():
    assert hasattr(AnalyticsService, "get_overview_kpis")
    assert hasattr(AnalyticsService, "get_category_distribution")
    assert hasattr(AnalyticsService, "get_priority_distribution")
    assert hasattr(AnalyticsService, "get_sentiment_distribution")
