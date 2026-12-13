from fastapi import APIRouter, HTTPException
from app.schemas.doctor import DoctorCreate, DoctorUpdate, DoctorResponse
from app.core.database import get_db_connection

router = APIRouter()

@router.post("/", response_model=DoctorResponse)
def create_doctor(doctor: DoctorCreate):
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """INSERT INTO doctors
                   (name, specialization, department_id, phone, email,
                    experience_years, license_number)
                   VALUES (%s,%s,%s,%s,%s,%s,%s)""",
                (doctor.name, doctor.specialization, doctor.department_id,
                 doctor.phone, doctor.email, doctor.experience_years,
                 doctor.license_number)
            )
            return {**doctor.dict(), "id": cur.lastrowid}
    finally:
        conn.close()

@router.get("/", response_model=list[DoctorResponse])
def list_doctors():
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM doctors")
            return cur.fetchall()
    finally:
        conn.close()

@router.get("/{doctor_id}", response_model=DoctorResponse)
def get_doctor(doctor_id: int):
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM doctors WHERE id=%s", (doctor_id,))
            row = cur.fetchone()
            if not row:
                raise HTTPException(404, "Doctor not found")
            return row
    finally:
        conn.close()

@router.put("/{doctor_id}", response_model=DoctorResponse)
def update_doctor(doctor_id: int, doctor: DoctorUpdate):
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            fields = doctor.dict(exclude_unset=True)
            if not fields:
                raise HTTPException(400, "No fields to update")
            set_clause = ", ".join(f"{k}=%s" for k in fields)
            values = list(fields.values()) + [doctor_id]
            cur.execute(f"UPDATE doctors SET {set_clause} WHERE id=%s", values)
            cur.execute("SELECT * FROM doctors WHERE id=%s", (doctor_id,))
            return cur.fetchone()
    finally:
        conn.close()

@router.delete("/{doctor_id}")
def delete_doctor(doctor_id: int):
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM doctors WHERE id=%s", (doctor_id,))
            if cur.rowcount == 0:
                raise HTTPException(404, "Doctor not found")
            return {"message": "Doctor deleted"}
    finally:
        conn.close()