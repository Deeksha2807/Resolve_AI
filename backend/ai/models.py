from pydantic import BaseModel
from typing import Optional

class ClassificationResult(BaseModel):
    predicted_category: str
    confidence_score: float
    provider: str
    model_name: str
    processing_time: float

class SentimentResult(BaseModel):
    sentiment: str
    urgency_score: float
    confidence: float
    provider: str
    model_name: str
    processing_time: float

class PriorityResult(BaseModel):
    predicted_priority: str
    priority_score: float
    confidence: float
    reason: str
    provider: str
    model_name: str
    processing_time: float

class RecommendationResult(BaseModel):
    technician_id: str
    name: str
    score: float
    confidence: float
    reason: str

class ResolutionResult(BaseModel):
    estimated_resolution_time: float # in hours
    estimated_completion: str # ISO string
    confidence: float
    reason: str
