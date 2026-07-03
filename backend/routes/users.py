from fastapi import APIRouter, Depends
from backend.auth.dependencies import get_current_user, RoleChecker
from backend.models.user import User
from backend.schemas.user import UserResponse

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/me", response_model=UserResponse)
def read_current_user(current_user: User = Depends(get_current_user)):
    """Retrieve details for the currently logged-in user."""
    return current_user

@router.get("/admin-only")
def admin_only_endpoint(current_user: User = Depends(RoleChecker(["admin"]))):
    """Test endpoint accessible only to administrators."""
    return {
        "message": f"Hello Admin {current_user.full_name}, access granted!",
        "role": current_user.role
    }

@router.get("/technician-only")
def technician_only_endpoint(current_user: User = Depends(RoleChecker(["technician", "admin"]))):
    """Test endpoint accessible to technicians and administrators."""
    return {
        "message": f"Hello {current_user.full_name}, access granted as Technician (or Admin)!",
        "role": current_user.role
    }

@router.get("/user-only")
def user_only_endpoint(current_user: User = Depends(RoleChecker(["user", "technician", "admin"]))):
    """Test endpoint accessible to registered users of all categories."""
    return {
        "message": f"Hello {current_user.full_name}, access granted to standard portal services!",
        "role": current_user.role
    }
