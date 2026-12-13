# from fastapi import APIRouter, HTTPException
# from app.schemas.appointment import AppointmentCreate, AppointmentResponse
# from app.core.database import get_db_connection

# router = APIRouter()

# @router.post("/", response_model=AppointmentResponse)
# def book_appointment(appt: AppointmentCreate):
#     conn = get_db_connection()
#     try:
#         with conn.cursor() as cur:
#             cur.execute(
#                 "SELECT id FROM appointments WHERE doctor_id=%s AND appointment_date=%s",
#                 (appt.doctor_id, appt.appointment_date)
#             )
#             if cur.fetchone():
#                 raise HTTPException(409, "Doctor already booked at this time")
#             cur.execute(
#                 """INSERT INTO appointments
#                    (patient_id, doctor_id, appointment_date, reason, status)
#                    VALUES (%s,%s,%s,%s,%s)""",
#                 (appt.patient_id, appt.doctor_id, appt.appointment_date,
#                  appt.reason, appt.status)
#             )
#             return {**appt.dict(), "id": cur.lastrowid}
#     finally:
#         conn.close()

# @router.get("/", response_model=list[AppointmentResponse])
# def list_appointments():
#     conn = get_db_connection()
#     try:
#         with conn.cursor() as cur:
#             cur.execute("SELECT * FROM appointments")
#             return cur.fetchall()
#     finally:
#         conn.close()

# @router.get("/{appt_id}", response_model=AppointmentResponse)
# def get_appointment(appt_id: int):
#     conn = get_db_connection()
#     try:
#         with conn.cursor() as cur:
#             cur.execute("SELECT * FROM appointments WHERE id=%s", (appt_id,))
#             row = cur.fetchone()
#             if not row:
#                 raise HTTPException(404, "Appointment not found")
#             return row
#     finally:
#         conn.close()

# @router.delete("/{appt_id}")
# def cancel_appointment(appt_id: int):
#     conn = get_db_connection()
#     try:
#         with conn.cursor() as cur:
#             cur.execute("DELETE FROM appointments WHERE id=%s", (appt_id,))
#             if cur.rowcount == 0:
#                 raise HTTPException(404, "Appointment not found")
#             return {"message": "Appointment cancelled"}
#     finally:
#         conn.close()
from fastapi import APIRouter, HTTPException
from app.schemas.appointment import AppointmentCreate, AppointmentResponse
from app.core.database import get_db_connection

router = APIRouter()

@router.post("/", response_model=AppointmentResponse)
def book_appointment(appt: AppointmentCreate):
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            # 1. Check if doctor is booked
            cur.execute(
                "SELECT id FROM appointments WHERE doctor_id=%s AND appointment_date=%s",
                (appt.doctor_id, appt.appointment_date)
            )
            if cur.fetchone():
                raise HTTPException(409, "Doctor already booked at this time")
            
            # 2. FIX THE DATE FORMAT: Convert T to space
            formatted_date = appt.appointment_date.strftime('%Y-%m-%d %H:%M:%S')
            
            cur.execute(
                """INSERT INTO appointments
                   (patient_id, doctor_id, appointment_date, reason, status)
                   VALUES (%s,%s,%s,%s,%s)""",
                (appt.patient_id, appt.doctor_id, formatted_date,
                 appt.reason, appt.status)
            )
            return {**appt.dict(), "id": cur.lastrowid}
    finally:
        conn.close()