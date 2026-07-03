from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field

class ComplaintBase(BaseModel):
    title: str = Field(..., min_length=5, max_length=255)
    description: str = Field(..., min_length=10)

class ComplaintCreate(ComplaintBase):
    pass

class ComplaintResponse(ComplaintBase):
    id: UUID
    customer_id: UUID
    assigned_technician_id: UUID | None = None
    status: str
    created_at: datetime
    
    # AI Fields
    category: str | None = None
    predicted_category: str | None = None
    confidence_score: float | None = None
    needs_review: bool
    
    # AI Metadata
    ai_model: str | None = None
    ai_provider: str | None = None
    ai_processing_time: float | None = None
    ai_processed_at: datetime | None = None
    
    summary: str | None = None
    sentiment: str | None = None
    urgency_score: float | None = None
    predicted_priority: str | None = None
    priority_score: float | None = None
    predicted_resolution_time: float | None = None

    model_config = ConfigDict(from_attributes=True)
