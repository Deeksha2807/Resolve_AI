import uuid
from sqlalchemy import Column, ForeignKey, Float, String, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from backend.config.database import Base

class DuplicateSuggestion(Base):
    __tablename__ = "duplicate_suggestions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    complaint_id = Column(UUID(as_uuid=True), ForeignKey("complaints.id"), nullable=False)
    similar_complaint_id = Column(UUID(as_uuid=True), ForeignKey("complaints.id"), nullable=False)
    similarity_score = Column(Float, nullable=False)
    
    # pending, reviewed, ignored, confirmed
    status = Column(String(50), nullable=False, default="pending")
    
    reviewed_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    reviewed_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
