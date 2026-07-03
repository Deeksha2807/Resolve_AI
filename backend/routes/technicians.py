from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from backend.config.database import get_db
from backend.models.technician import TechnicianProfile
from backend.models.user import User
from backend.schemas.technician import TechnicianCreate, TechnicianResponse
from backend.auth.dependencies import get_current_user, RoleChecker

router = APIRouter(prefix="/technicians", tags=["Technicians"])

@router.get("/", response_model=list[TechnicianResponse])
def get_technicians(
    current_user: User = Depends(RoleChecker(["admin"])), 
    db: Session = Depends(get_db)
):
    return db.query(TechnicianProfile).all()

@router.post("/", response_model=TechnicianResponse, status_code=status.HTTP_201_CREATED)
def create_technician(
    tech_in: TechnicianCreate,
    current_user: User = Depends(RoleChecker(["admin"])),
    db: Session = Depends(get_db)
):
    # Ensure user exists and is a technician
    user = db.query(User).filter(User.id == tech_in.user_id).first()
    if not user or user.role != "technician":
        raise HTTPException(status_code=400, detail="User not found or not a technician")

    existing = db.query(TechnicianProfile).filter(TechnicianProfile.user_id == tech_in.user_id).first()
    if existing:
        raise HTTPException(status_code=400, detail="Technician profile already exists")

    new_tech = TechnicianProfile(
        user_id=tech_in.user_id,
        specialization=tech_in.specialization
    )
    db.add(new_tech)
    db.commit()
    db.refresh(new_tech)
    return new_tech
