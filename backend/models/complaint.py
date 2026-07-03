import uuid
from sqlalchemy import Column, String, Text, ForeignKey, DateTime, Float, Boolean
# from pgvector.sqlalchemy import Vector
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from backend.config.database import Base

class Complaint(Base):
    __tablename__ = "complaints"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    customer_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    assigned_technician_id = Column(UUID(as_uuid=True), ForeignKey("technicians.id"), nullable=True)
    
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    status = Column(String(50), nullable=False, default="open") # open, assigned, resolved, closed
    
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # AI Extension Fields (Phase 3 Prep)
    category = Column(String(100), nullable=True) # Manual/Admin value
    predicted_category = Column(String(100), nullable=True) # AI Prediction
    confidence_score = Column(Float, nullable=True)
    needs_review = Column(Boolean, nullable=False, default=False)
    
    # AI Metadata
    ai_model = Column(String(100), nullable=True)
    ai_provider = Column(String(100), nullable=True)
    ai_processing_time = Column(Float, nullable=True)
    ai_processed_at = Column(DateTime(timezone=True), nullable=True)
    
    summary = Column(Text, nullable=True)
    sentiment = Column(String(50), nullable=True)
    urgency_score = Column(Float, nullable=True)
    sentiment_confidence = Column(Float, nullable=True)
    sentiment_processed_at = Column(DateTime(timezone=True), nullable=True)
    predicted_priority = Column(String(50), nullable=True)
    priority_score = Column(Float, nullable=True)
    priority_confidence = Column(Float, nullable=True)
    priority_reason = Column(Text, nullable=True)
    
    # Resolution Time Prediction
    predicted_resolution_time = Column(Float, nullable=True) # in hours
    predicted_completion_time = Column(DateTime(timezone=True), nullable=True)
    resolution_confidence = Column(Float, nullable=True)
    resolution_reason = Column(Text, nullable=True)
    
    # Smart Technician Recommendation
    recommended_technician_id = Column(UUID(as_uuid=True), ForeignKey('users.id'), nullable=True)
    recommendation_score = Column(Float, nullable=True)
    recommendation_confidence = Column(Float, nullable=True)
    recommendation_reason = Column(Text, nullable=True)
    
    # Vector Embedding
    # embedding = Column(Vector(768), nullable=True)