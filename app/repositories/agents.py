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


def insert_agent(agent_data: dict):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            created_agent = cur.execute("INSERT INTO field_agents (agent_id, full_name, mobile_number, branch_office_id) VALUES (%s, %s, %s, %s) RETURNING id, agent_id, full_name, mobile_number, branch_office_id", (agent_data["agent_id"], agent_data["full_name"], agent_data["mobile_number"], agent_data["branch_office_id"])).fetchone()

            return created_agent
