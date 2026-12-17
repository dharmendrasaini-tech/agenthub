from psycopg.rows import dict_row
from app.database import get_connection



def get_all_branches():
    #Fetch every branch from the database ordered by id

    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute("SELECT id, branch_code, branch_name FROM branch_offices ORDER BY id")

            return cur.fetchall()
        


def get_branch_by_id(branch_id: int):

    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            branch =  cur.execute("SELECT id, branch_code, branch_name FROM branch_offices WHERE id = %s", (branch_id,)).fetchone()

            return branch


def insert_branch(branch_data: dict):

    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            return cur.execute("INSERT INTO branch_offices (branch_code, branch_name) VALUES (%s, %s) RETURNING id, branch_code, branch_name", (branch_data["branch_code"], branch_data["branch_name"])).fetchone()



def update_branch(branch_id: int, branch_data: dict):

    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            update_result = cur.execute("""UPDATE branch_offices SET branch_name = %s WHERE id = %s RETURNING id, branch_code, branch_name""", (branch_data["branch_name"], branch_id)).fetchone()

            return update_result
