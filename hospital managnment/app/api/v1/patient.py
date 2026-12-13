from fastapi import APIRouter, HTTPException
from app.schemas.patient import PatientCreate, PatientUpdate, PatientResponse
from app.core.database import get_db_connection

router = APIRouter()

@router.post("/", response_model=PatientResponse)
def create_patient(patient: PatientCreate):
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """INSERT INTO patients
                   (name, age, gender, phone, email, address, blood_group, admission_date)
                   VALUES (%s,%s,%s,%s,%s,%s,%s,%s)""",
                (patient.name, patient.age, patient.gender, patient.phone,
                 patient.email, patient.address, patient.blood_group,
                 patient.admission_date)
            )
            return {**patient.dict(), "id": cur.lastrowid}
    finally:
        conn.close()

@router.get("/", response_model=list[PatientResponse])
def list_patients():
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM patients")
            return cur.fetchall()
    finally:
        conn.close()

@router.get("/{patient_id}", response_model=PatientResponse)
def get_patient(patient_id: int):
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM patients WHERE id=%s", (patient_id,))
            row = cur.fetchone()
            if not row:
                raise HTTPException(404, "Patient not found")
            return row
    finally:
        conn.close()

@router.put("/{patient_id}", response_model=PatientResponse)
def update_patient(patient_id: int, patient: PatientUpdate):
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            fields = patient.dict(exclude_unset=True)
            if not fields:
                raise HTTPException(400, "No fields to update")
            set_clause = ", ".join(f"{k}=%s" for k in fields)
            values = list(fields.values()) + [patient_id]
            cur.execute(f"UPDATE patients SET {set_clause} WHERE id=%s", values)
            cur.execute("SELECT * FROM patients WHERE id=%s", (patient_id,))
            return cur.fetchone()
    finally:
        conn.close()

@router.delete("/{patient_id}")
def delete_patient(patient_id: int):
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM patients WHERE id=%s", (patient_id,))
            if cur.rowcount == 0:
                raise HTTPException(404, "Patient not found")
            return {"message": "Patient deleted"}
    finally:
        conn.close()