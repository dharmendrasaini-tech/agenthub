from app.database import get_connection
from psycopg.rows import dict_row


def get_issue_by_id(issue_id: int):

    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            return cur.execute(
                """SELECT issues.id,
                          field_agents.agent_id,
                          branch_offices.branch_code,
                          issues.category,
                          issues.description,
                          registrar.employee_id AS registered_by,
                          issues.registered_at,
                          issues.status,
                          assignee.employee_id AS assigned_to,
                          issues.resolution_notes,
                          resolver.employee_id AS resolved_by,
                          issues.resolved_at
                    FROM issues
                    JOIN field_agents ON field_agents.id = issues.field_agent_id
                    JOIN branch_offices ON branch_offices.id = issues.branch_office_id
                    JOIN staff as registrar ON registrar.id = issues.registered_by
                    LEFT JOIN staff AS assignee ON assignee.id = issues.assigned_to
                    LEFT JOIN staff AS resolver ON resolver.id = issues.resolved_by
                    WHERE issues.id = %s""", (issue_id,)).fetchone()


def get_all_issues(status: str | None=None, assigned_to: str | None=None):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            return cur.execute(
                """SELECT issues.id,
                          field_agents.agent_id,
                          branch_offices.branch_code,
                          issues.category,
                          issues.description,
                          registrar.employee_id AS registered_by,
                          issues.registered_at,
                          issues.status,
                          assignee.employee_id AS assigned_to,
                          issues.resolution_notes,
                          resolver.employee_id AS resolved_by,
                          issues.resolved_at
                    FROM issues
                    JOIN field_agents ON field_agents.id = issues.field_agent_id
                    JOIN branch_offices ON branch_offices.id = issues.branch_office_id
                    JOIN staff AS registrar ON registrar.id = issues.registered_by
                    LEFT JOIN staff AS assignee ON assignee.id = issues.assigned_to
                    LEFT JOIN staff AS resolver ON resolver.id = issues.resolved_by
                    WHERE (%s :: text IS NULL OR issues.status = %s)
                    AND (%s :: text IS NULL OR assignee.employee_id = %s)
                    ORDER BY issues.id
                    """,(status,status,assigned_to,assigned_to)
            ).fetchall()


def insert_issue(issue_data: dict):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            return cur.execute(
                """INSERT INTO issues(field_agent_id, branch_office_id, category, description, registered_by) VALUES (%s, %s, %s, %s, %s) RETURNING id""",(issue_data["field_agent_id"], issue_data["branch_office_id"], issue_data["category"], issue_data["description"], issue_data["registered_by"])).fetchone()


def update_assignment(issue_id: int, staff_id: int):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """UPDATE issues
                   SET assigned_to = %s
                   WHERE id = %s""",
                   (staff_id, issue_id))


def start_issue(issue_id: int):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """UPDATE issues
                   SET status = 'IN_PROGRESS'
                   WHERE id = %s AND status = 'REGISTERED'
                """,(issue_id,))


def resolve_issue(issue_id: int, resolution_notes: str):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """UPDATE issues
                   SET status = 'RESOLVED',
                   resolution_notes = %s,
                   resolved_by = assigned_to,
                   resolved_at = CURRENT_TIMESTAMP
                   WHERE id = %s AND status = 'IN_PROGRESS'
                   """,(resolution_notes, issue_id))
