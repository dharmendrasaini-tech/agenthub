from app.database import get_connection
from psycopg.rows import dict_row


def get_all_agents():
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            return cur.execute("""SELECT id, agent_id, full_name, mobile_number, branch_office_id FROM field_agents ORDER BY id""").fetchall()


def get_agent_by_agent_id(agent_id: str):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            return cur.execute("""SELECT id, agent_id, full_name, mobile_number, branch_office_id FROM field_agents WHERE agent_id = %s""", (agent_id,)).fetchone()
