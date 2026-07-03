import logging
from datetime import datetime
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session
from backend.config.database import get_db, SessionLocal
from backend.config.settings import settings
from backend.models.complaint import Complaint
from backend.models.user import User
from backend.schemas.complaint import ComplaintCreate, ComplaintResponse
from backend.auth.dependencies import get_current_user, RoleChecker
from backend.ai.pipeline import process_all_ai_features
from pydantic import BaseModel

router = APIRouter(prefix="/complaints", tags=["Complaints"])
logger = logging.getLogger(__name__)

@router.get("/", response_model=list[ComplaintResponse])
def get_complaints(
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    if current_user.role == "admin":
        return db.query(Complaint).all()
    else:
        return db.query(Complaint).filter(Complaint.customer_id == current_user.id).all()

@router.post("/", response_model=ComplaintResponse, status_code=status.HTTP_201_CREATED)
def create_complaint(
    complaint_in: ComplaintCreate,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(RoleChecker(["user", "admin"])),
    db: Session = Depends(get_db)
):
    new_complaint = Complaint(
        customer_id=current_user.id,
        title=complaint_in.title,
        description=complaint_in.description
    )
    db.add(new_complaint)
    db.commit()
    db.refresh(new_complaint)
    
    background_tasks.add_task(
        process_all_ai_features, 
        new_complaint.id, 
        new_complaint.title, 
        new_complaint.description
    )
    
    return new_complaint

class CategoryOverride(BaseModel):
    category: str

@router.patch("/{complaint_id}/category", response_model=ComplaintResponse)
def override_category(
    complaint_id: UUID,
    override_in: CategoryOverride,
    current_user: User = Depends(RoleChecker(["admin"])),
    db: Session = Depends(get_db)
):
    complaint = db.query(Complaint).filter(Complaint.id == complaint_id).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
        
    complaint.category = override_in.category
    complaint.needs_review = False
    db.commit()
    db.refresh(complaint)
    return complaint

from backend.models.duplicate import DuplicateSuggestion

@router.get("/{complaint_id}/duplicates")
def get_complaint_duplicates(
    complaint_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    suggestions = db.query(DuplicateSuggestion).filter(
        DuplicateSuggestion.complaint_id == complaint_id
    ).all()
    
    # Enrich with the actual complaint data
    results = []
    for s in suggestions:
        match = db.query(Complaint).filter(Complaint.id == s.similar_complaint_id).first()
        if match:
            results.append({
                "id": s.id,
                "complaint_id": match.id,
                "similarity": s.similarity_score,
                "title": match.title,
                "status": match.status,
                "created_at": match.created_at
            })
    return {"duplicates": results}

@router.get("/admin/duplicate-suggestions")
def get_all_duplicate_suggestions(
    current_user: User = Depends(RoleChecker(["admin"])),
    db: Session = Depends(get_db)
):
    suggestions = db.query(DuplicateSuggestion).filter(DuplicateSuggestion.status == "pending").all()
    return suggestions

@router.get("/{complaint_id}/recommendations")
async def get_complaint_recommendations(
    complaint_id: UUID,
    current_user: User = Depends(RoleChecker(["admin"])),
    db: Session = Depends(get_db)
):
    from backend.ai.recommender import TechnicianRecommender
    recommender = TechnicianRecommender()
    recommendations = await recommender.get_recommendations(complaint_id)
    return {"recommendations": recommendations}

class AssignRequest(BaseModel):
    technician_id: UUID

@router.post("/{complaint_id}/assign")
def assign_technician(
    complaint_id: UUID,
    req: AssignRequest,
    current_user: User = Depends(RoleChecker(["admin"])),
    db: Session = Depends(get_db)
):
    from fastapi import HTTPException
    complaint = db.query(Complaint).filter(Complaint.id == complaint_id).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
        
    technician = db.query(User).filter(User.id == req.technician_id, User.role == "technician").first()
    if not technician:
        raise HTTPException(status_code=404, detail="Technician not found")
        
    complaint.assigned_to = technician.id
    if complaint.status == "open":
        complaint.status = "in_progress"
        
    db.commit()
    db.refresh(complaint)
    return complaint

