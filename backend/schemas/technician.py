from uuid import UUID
from pydantic import BaseModel, ConfigDict

class TechnicianBase(BaseModel):
    specialization: str

class TechnicianCreate(TechnicianBase):
    user_id: UUID

class TechnicianResponse(TechnicianBase):
    id: UUID
    user_id: UUID
    status: str

    model_config = ConfigDict(from_attributes=True)
