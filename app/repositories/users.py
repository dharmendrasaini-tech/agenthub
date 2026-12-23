from app.database import get_connection
from psycopg.rows import dict_row



def insert_user(user_data: dict):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            return cur.execute("""INSERT INTO users (staff_id, password_hash, role) VALUES (%s, %s, %s) RETURNING id, staff_id, role, is_active""", (user_data["staff_id"], user_data["password_hash"], user_data["role"])).fetchone()

        