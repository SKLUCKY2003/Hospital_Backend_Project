from pydantic import BaseModel, EmailStr
from typing import Optional

class DoctorCreate(BaseModel):
    name: str
    specialization: str
    department_id: int
    phone: str
    email: EmailStr
    experience_years: int
    license_number: str

class DoctorUpdate(BaseModel):
    name: Optional[str] = None
    specialization: Optional[str] = None
    department_id: Optional[int] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    experience_years: Optional[int] = None

class DoctorResponse(DoctorCreate):
    id: int