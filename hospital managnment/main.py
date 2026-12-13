from fastapi import FastAPI
from app.api.v1 import patient, doctor, department, appointment

app = FastAPI(title="Hospital Management System")

@app.get("/")
def home():
    return {"message": "Hospital API is working"}

app.include_router(patient.router,     prefix="/api/v1/patient",     tags=["patient"])
app.include_router(doctor.router,      prefix="/api/v1/doctor",      tags=["doctor"])
app.include_router(department.router,  prefix="/api/v1/department",  tags=["department"])
app.include_router(appointment.router, prefix="/api/v1/appointment", tags=["appointment"])