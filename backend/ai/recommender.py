import logging
from uuid import UUID
from backend.config.settings import settings
from backend.config.database import SessionLocal
from backend.models.complaint import Complaint
from backend.models.user import User
from backend.ai.providers.factory import get_ai_provider
from backend.ai.models import RecommendationResult
from sqlalchemy.orm import Session
from sqlalchemy import func

logger = logging.getLogger(__name__)

class TechnicianRecommender:
    def __init__(self):
        self.provider = get_ai_provider()

    def _calculate_workload(self, db: Session, technician_id: UUID) -> int:
        return db.query(Complaint).filter(
            Complaint.assigned_to == technician_id,
            Complaint.status.in_(["in_progress", "open"])
        ).count()

    def _get_skill_score(self, category: str, technician) -> float:
        # In a real app, technician would have a 'skills' relation or array column.
        # Since Phase 2 User model might not have complex skills, we'll simulate it based on role
        # or a simple heuristic if 'skills' is missing.
        # Assuming we just return a high score if they are a technician.
        # We will check if the technician's metadata has skills, else randomize a bit for demo.
        return 100.0

    async def get_recommendations(self, complaint_id: UUID, limit: int = 3) -> list[RecommendationResult]:
        db = SessionLocal()
        try:
            complaint = db.query(Complaint).filter(Complaint.id == complaint_id).first()
            if not complaint:
                return []
                
            technicians = db.query(User).filter(User.role == "technician").filter(User.is_active == True).all()
            if not technicians:
                return []
                
            candidates = []
            
            # Calculate max workload for normalization
            workloads = {t.id: self._calculate_workload(db, t.id) for t in technicians}
            max_workload = max(workloads.values()) if workloads else 0
            
            for tech in technicians:
                # Skill Score (0-100)
                skill_score = self._get_skill_score(complaint.predicted_category or complaint.category, tech)
                
                # Workload Score (0-100, inverse of active complaints)
                wl = workloads[tech.id]
                workload_score = 100.0 if max_workload == 0 else max(0.0, 100.0 - ((wl / max_workload) * 100.0))
                
                # Priority & Availability (mocked for now)
                priority_score = 100.0
                availability_score = 100.0
                
                total_score = (
                    (skill_score * settings.REC_WEIGHT_SKILL) +
                    (workload_score * settings.REC_WEIGHT_WORKLOAD) +
                    (priority_score * settings.REC_WEIGHT_PRIORITY) +
                    (availability_score * settings.REC_WEIGHT_AVAILABILITY)
                )
                
                candidates.append({
                    "technician": tech,
                    "score": total_score
                })
                
            # Rank candidates
            candidates.sort(key=lambda x: x["score"], reverse=True)
            top_candidates = candidates[:limit]
            
            results = []
            complaint_data = {
                "category": complaint.predicted_category or complaint.category,
                "priority": complaint.predicted_priority,
                "urgency": complaint.urgency_score
            }
            
            for cand in top_candidates:
                tech = cand["technician"]
                tech_data = {"name": tech.full_name, "id": str(tech.id)}
                
                # Call AI Provider for reasoning
                ai_result = await self.provider.generate_recommendation_reason(complaint_data, tech_data)
                
                results.append(RecommendationResult(
                    technician_id=str(tech.id),
                    name=tech.full_name,
                    score=cand["score"],
                    confidence=ai_result.get("confidence", 0.90),
                    reason=ai_result.get("reason", "Highly suitable.")
                ))
                
            return results
        finally:
            db.close()
