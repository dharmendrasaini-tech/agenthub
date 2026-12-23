from app.exceptions import InvalidReferenceError, IssueNotFoundError, ActionNotAllowedError
from app.repositories import agents as agent_repo
from app.repositories import issues as issue_repo
from app.repositories import staff as staff_repo


def create_issue(issue_data: dict):

    agent = agent_repo.get_agent_by_agent_id(issue_data["agent_id"])

    if not agent:
        raise InvalidReferenceError("Agent does not exist.")

    staff_member = staff_repo.get_staff_by_employee_id(issue_data["registered_by"])

    if not staff_member:
        raise InvalidReferenceError("Staff member does not exist.")

    new_issue = issue_repo.insert_issue(
        {"field_agent_id": agent["id"], "branch_office_id": agent["branch_office_id"], "category": issue_data["category"], "description": issue_data["description"], "registered_by": staff_member["id"]}
        )

    return issue_repo.get_issue_by_id(new_issue["id"])


def assign_issue(issue_id: int, employee_id: str):
    #Does the issue exist
    issue = issue_repo.get_issue_by_id(issue_id)

    if not issue:
        raise IssueNotFoundError("Issue not found")

    #Is it already resolved
    if issue["status"] == "RESOLVED":
        raise ActionNotAllowedError("Issue is already resolved.")

    #does staff member exists
    staff_member = staff_repo.get_staff_by_employee_id(employee_id)

    if not staff_member:
        raise InvalidReferenceError("Staff member does not exist.")

    if issue["assigned_to"] == employee_id:
        raise ActionNotAllowedError("Issue is already assigned to this staff member.")

    issue_repo.update_assignment(issue_id, staff_member["id"])

    return issue_repo.get_issue_by_id(issue_id)


def start_issue(issue_id: int):

    #Does the issue exist
    issue = issue_repo.get_issue_by_id(issue_id)

    if not issue:
        raise IssueNotFoundError("Issue not found")

    #Is the issue registered
    if issue["status"] != "REGISTERED":
        raise ActionNotAllowedError("Only a registered issue can be started.")

    #Is somebody assigned
    if not issue["assigned_to"]:
        raise ActionNotAllowedError("Issue is not assigned to anyone.")

    issue_repo.start_issue(issue_id)

    return issue_repo.get_issue_by_id(issue_id)


def resolve_issue(issue_id: int, resolution_notes: str):

    issue = issue_repo.get_issue_by_id(issue_id)

    if not issue:
        raise IssueNotFoundError("Issue not found")

    if issue["status"] != "IN_PROGRESS":
        raise ActionNotAllowedError("Only an issue in progress can be resolved.")

    issue_repo.resolve_issue(issue_id, resolution_notes)

    return issue_repo.get_issue_by_id(issue_id)
