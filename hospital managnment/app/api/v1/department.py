from fastapi import APIRouter, HTTPException
from app.schemas.department import DepartmentCreate, DepartmentResponse
from app.core.database import get_db_connection

router = APIRouter()

@router.post("/", response_model=DepartmentResponse)
def create_department(dept: DepartmentCreate):
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO departments (name, description) VALUES (%s, %s)",
                (dept.name, dept.description)
            )
            return {"id": cur.lastrowid, **dept.dict()}
    finally:
        conn.close()

@router.get("/")
def list_departments():
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM departments")
            return cur.fetchall()
    finally:
        conn.close()

@router.get("/{dept_id}")
def get_department(dept_id: int):
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM departments WHERE id=%s", (dept_id,))
            row = cur.fetchone()
            if not row:
                raise HTTPException(404, "Department not found")
            return row
    finally:
        conn.close()

@router.delete("/{dept_id}")
def delete_department(dept_id: int):
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM departments WHERE id=%s", (dept_id,))
            if cur.rowcount == 0:
                raise HTTPException(404, "Department not found")
            return {"message": "Deleted"}
    finally:
        conn.close()