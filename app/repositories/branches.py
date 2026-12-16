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

 
            
