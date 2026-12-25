from app.database import get_connection
from psycopg.rows import dict_row



def insert_user(user_data: dict):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            return cur.execute("""INSERT INTO users (staff_id, password_hash, role) VALUES (%s, %s, %s) RETURNING id, staff_id, role, is_active""", (user_data["staff_id"], user_data["password_hash"], user_data["role"])).fetchone()



def get_user_by_employee_id(employee_id: str):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            return cur.execute(
                """SELECT staff.employee_id, staff.full_name, users.password_hash, users.role, users.is_active
                FROM users
                JOIN staff ON staff.id = users.staff_id
                WHERE staff.employee_id = %s """,(employee_id,)).fetchone()

            
