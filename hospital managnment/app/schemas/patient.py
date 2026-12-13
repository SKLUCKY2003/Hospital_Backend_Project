from pydantic import BaseModel, EmailStr
from datetime import date
from typing import Optional

class PatientCreate(BaseModel):
    name: str
    age: int
    gender: str
    phone: str
    email: EmailStr
    address: str
    blood_group: str
    admission_date: Optional[date] = None

class PatientUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    gender: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    address: Optional[str] = None
    blood_group: Optional[str] = None

class PatientResponse(PatientCreate):
    id: int