from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.config.database import get_db
from backend.auth.dependencies import RoleChecker
from backend.models.user import User
from backend.ai.analytics_service import AnalyticsService

router = APIRouter(prefix="/analytics", tags=["Analytics"])

@router.get("/overview")
def get_analytics_overview(
    current_user: User = Depends(RoleChecker(["admin"])),
    db: Session = Depends(get_db)
):
    kpis = AnalyticsService.get_overview_kpis(db)
    category_dist = AnalyticsService.get_category_distribution(db)
    priority_dist = AnalyticsService.get_priority_distribution(db)
    sentiment_dist = AnalyticsService.get_sentiment_distribution(db)
    
    return {
        "kpis": kpis,
        "category_distribution": category_dist,
        "priority_distribution": priority_dist,
        "sentiment_distribution": sentiment_dist
    }
