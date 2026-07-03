import logging
from uuid import UUID
from backend.ai.providers.factory import get_ai_provider
from backend.config.settings import settings
from backend.models.complaint import Complaint
from backend.models.duplicate import DuplicateSuggestion
from sqlalchemy.orm import Session
from sqlalchemy import or_

logger = logging.getLogger(__name__)

class DuplicateDetector:
    def __init__(self):
        self.provider = get_ai_provider()

    async def generate_embedding(self, title: str, description: str) -> list[float]:
        text = f"Title: {title}\nDescription: {description}"
        return await self.provider.embed_text(text)

    def find_and_store_duplicates(
        self, db: Session, complaint_id: UUID, embedding: list[float]
    ) -> list[DuplicateSuggestion]:
        try:
            # We use pgvector's cosine distance operator `<=>`
            # Cosine similarity = 1 - Cosine distance
            
            threshold_distance = 1.0 - settings.DUPLICATE_WARNING_THRESHOLD
            
            # Find closest matches excluding current complaint and closed complaints
            similar_complaints = (
                db.query(Complaint, Complaint.embedding.cosine_distance(embedding).label('distance'))
                .filter(Complaint.id != complaint_id)
                .filter(Complaint.status != 'closed')
                .filter(Complaint.embedding.is_not(None))
                .filter(Complaint.embedding.cosine_distance(embedding) < threshold_distance)
                .order_by('distance')
                .limit(settings.MAX_DUPLICATE_RESULTS)
                .all()
            )
            
            suggestions = []
            for match, distance in similar_complaints:
                similarity_score = 1.0 - distance
                
                # Check if suggestion already exists
                existing = db.query(DuplicateSuggestion).filter(
                    DuplicateSuggestion.complaint_id == complaint_id,
                    DuplicateSuggestion.similar_complaint_id == match.id
                ).first()
                
                if not existing:
                    suggestion = DuplicateSuggestion(
                        complaint_id=complaint_id,
                        similar_complaint_id=match.id,
                        similarity_score=similarity_score,
                        status="pending"
                    )
                    db.add(suggestion)
                    suggestions.append(suggestion)
                    
            db.flush() # flush to get IDs without committing yet, pipeline handles commit
            return suggestions
            
        except Exception as e:
            logger.error(f"Failed to find duplicates for complaint {complaint_id}: {e}")
            return []
