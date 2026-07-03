from sqlalchemy.orm import Session
from sqlalchemy import func
from backend.models.complaint import Complaint
from backend.models.duplicate import DuplicateSuggestion

class AnalyticsService:
    @staticmethod
    def get_overview_kpis(db: Session) -> dict:
        total = db.query(Complaint).count()
        open_complaints = db.query(Complaint).filter(Complaint.status == "open").count()
        resolved_complaints = db.query(Complaint).filter(Complaint.status == "resolved").count()
        
        avg_urgency = db.query(func.avg(Complaint.urgency_score)).scalar() or 0.0
        p1_critical = db.query(Complaint).filter(Complaint.predicted_priority == "P1 - Critical").count()
        total_dups = db.query(DuplicateSuggestion).count()
        
        return {
            "total_complaints": total,
            "open_complaints": open_complaints,
            "resolved_complaints": resolved_complaints,
            "average_urgency": round(avg_urgency, 1),
            "critical_p1_count": p1_critical,
            "total_duplicates": total_dups
        }

    @staticmethod
    def get_category_distribution(db: Session) -> list[dict]:
        results = db.query(
            Complaint.predicted_category, 
            func.count(Complaint.id)
        ).group_by(Complaint.predicted_category).all()
        
        return [{"category": r[0] or "Unclassified", "count": r[1]} for r in results]

    @staticmethod
    def get_priority_distribution(db: Session) -> list[dict]:
        results = db.query(
            Complaint.predicted_priority, 
            func.count(Complaint.id)
        ).group_by(Complaint.predicted_priority).all()
        
        return [{"priority": r[0] or "Unassigned", "count": r[1]} for r in results]

    @staticmethod
    def get_sentiment_distribution(db: Session) -> list[dict]:
        results = db.query(
            Complaint.sentiment, 
            func.count(Complaint.id)
        ).group_by(Complaint.sentiment).all()
        
        return [{"sentiment": r[0] or "Unknown", "count": r[1]} for r in results]
