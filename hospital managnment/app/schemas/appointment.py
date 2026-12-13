from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class AppointmentCreate(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_date: datetime
    reason: str
    status: str = "scheduled"

class AppointmentResponse(AppointmentCreate):
    id: int