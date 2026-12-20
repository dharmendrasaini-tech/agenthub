from app.database import get_connection
from psycopg.rows import dict_row


def get_all_staff():
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            return cur.execute("SELECT id, employee_id, full_name, role FROM staff ORDER BY id").fetchall()


def get_staff_by_employee_id(employee_id: str):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            return cur.execute("SELECT id, employee_id, full_name, role FROM staff WHERE employee_id = %s", (employee_id,)).fetchone()


def insert_staff(staff_data: dict):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            return cur.execute("""INSERT INTO staff (employee_id, full_name, role) VALUES (%s, %s, %s) RETURNING id, employee_id, full_name, role""", (staff_data["employee_id"], staff_data["full_name"], staff_data["role"])).fetchone()


def update_staff(employee_id: str, staff_data: dict):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            return cur.execute("UPDATE staff SET full_name = COALESCE(%s, full_name), role = COALESCE(%s, role) WHERE employee_id = %s RETURNING id, employee_id, full_name, role", (staff_data.get("full_name"), staff_data.get("role"), employee_id)).fetchone()
