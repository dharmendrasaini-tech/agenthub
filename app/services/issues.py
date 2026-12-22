from app.exceptions import InvalidReferenceError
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
