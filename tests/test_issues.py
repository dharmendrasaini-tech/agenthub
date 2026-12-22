from app.main import app
from fastapi.testclient import TestClient
from app.repositories import issues as issue_repo
from app.repositories import agents as agent_repo
from app.repositories import staff as staff_repo

client = TestClient(app)


def test_get_issue(monkeypatch):

    #Arrange
    issue_id = 999
    expected_result = {
        "id": 999,
        "agent_id": "AG999",
        "branch_code": "TST",
        "category": "MOBILE_DEVICE",
        "description": "Device is not charging",
        "registered_by": "EMP999",
        "registered_at": "2026-12-15T10:00:00Z",
        "status": "REGISTERED",
        "assigned_to": None,
        "resolution_notes": None,
        "resolved_by": None,
        "resolved_at": None,
    }

    def fake_get_issue(_issue_id: int):

        return expected_result

    monkeypatch.setattr(issue_repo, "get_issue_by_id", fake_get_issue)

    #Act
    response = client.get(f"/issues/{issue_id}")

    #Assert
    assert response.status_code == 200
    assert response.json() == expected_result


def test_get_issue_issue_id_not_int():

    #Arrange
    issue_id = "abc"

    #Act
    response = client.get(f"/issues/{issue_id}")

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "int_parsing"


def test_get_issue_issue_id_zero():

    #Arrange
    issue_id = 0

    #Act
    response = client.get(f"/issues/{issue_id}")

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "greater_than"


def test_get_issue_issue_not_found(monkeypatch):

    #Arrange
    issue_id = 999

    def fake_get_issue_by_id(_issue_id: int):
        return None

    monkeypatch.setattr(issue_repo, "get_issue_by_id", fake_get_issue_by_id)

    #Act
    response = client.get(f"/issues/{issue_id}")

    #Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Issue not found"}


def test_list_issues(monkeypatch):

    #Arrange
    expected_result = [
    {
        "id": 998,
        "agent_id": "AG998",
        "branch_code": "TST",
        "category": "MOBILE_DEVICE",
        "description": "Device is not charging",
        "registered_by": "EMP998",
        "registered_at": "2026-12-15T10:00:00Z",
        "status": "REGISTERED",
        "assigned_to": None,
        "resolution_notes": None,
        "resolved_by": None,
        "resolved_at": None,
    },
    {
        "id": 999,
        "agent_id": "AG999",
        "branch_code": "TST",
        "category": "BIOMETRIC_DEVICE",
        "description": "Cable broken",
        "registered_by": "EMP998",
        "registered_at": "2026-12-15T10:00:00Z",
        "status": "RESOLVED",
        "assigned_to": "EMP999",
        "resolution_notes": "Cable replaced",
        "resolved_by": "EMP999",
        "resolved_at": "2026-12-16T10:00:00Z",
    },
]

    def fake_list_issues(status: str, assigned_to: str):
        return expected_result

    monkeypatch.setattr(issue_repo, "get_all_issues", fake_list_issues)

    #Act
    response = client.get("/issues")

    #Assert
    assert response.status_code == 200
    assert response.json() == expected_result


def test_list_issues_with_filter(monkeypatch):

    #Arrange
    expected_result = [
        {
            "id": 999,
            "agent_id": "AG999",
            "branch_code": "TST",
            "category": "BIOMETRIC_DEVICE",
            "description": "Cable broken",
            "registered_by": "EMP998",
            "registered_at": "2026-12-15T10:00:00Z",
            "status": "RESOLVED",
            "assigned_to": "EMP999",
            "resolution_notes": "Cable replaced",
            "resolved_by": "EMP999",
            "resolved_at": "2026-12-16T10:00:00Z",
        }
    ]

    def fake_list_issues(status: str | None, assigned_to: str | None):
        assert status ==  "RESOLVED"
        assert assigned_to == "EMP999"
        return expected_result

    monkeypatch.setattr(issue_repo, "get_all_issues", fake_list_issues)

    #Act
    response = client.get("/issues?status=RESOLVED&assigned_to=EMP999")

    #Assert
    assert response.status_code == 200
    assert response.json() == expected_result


def test_list_issues_invalid_status():

    #Act
    response = client.get("/issues?status=PASSED")

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "literal_error"


def test_create_issue(monkeypatch):

    #Arrange
    issue_data = {
        "agent_id": "AG999",
        "category": "MOBILE_DEVICE",
        "description": "Screen is broken",
        "registered_by": "EMP999",
    }

    expected_result = {
        "id": 999,
        "agent_id": "AG999",
        "branch_code": "TST",
        "category": "MOBILE_DEVICE",
        "description": "Screen is broken",
        "registered_by": "EMP999",
        "registered_at": "2026-12-15T10:00:00Z",
        "status": "REGISTERED",
        "assigned_to": None,
        "resolution_notes": None,
        "resolved_by": None,
        "resolved_at": None,
    }

    def fake_get_agent(_agent_id: str):
        return {"id": 10, "branch_office_id": 20}

    def fake_get_staff(_employee_id: str):
        return {"id": 30}

    def fake_insert_issue(new_data: dict):
        assert new_data["field_agent_id"] == 10
        assert new_data["branch_office_id"] == 20
        assert new_data["registered_by"] == 30
        return {"id": 999}

    def fake_get_issue(issue_id: int):
        return expected_result

    monkeypatch.setattr(agent_repo,"get_agent_by_agent_id", fake_get_agent)
    monkeypatch.setattr(staff_repo,"get_staff_by_employee_id", fake_get_staff)
    monkeypatch.setattr(issue_repo,"insert_issue", fake_insert_issue)
    monkeypatch.setattr(issue_repo,"get_issue_by_id", fake_get_issue)

    #Act
    response = client.post("/issues", json=issue_data)

    #Assert
    assert response.status_code == 201
    assert response.json() == expected_result


def test_create_issue_agent_not_found(monkeypatch):

    #Arrange
    issue_data = {
        "agent_id": "AG999",
        "category": "MOBILE_DEVICE",
        "description": "Screen is broken",
        "registered_by": "EMP999",
    }

    def fake_get_agent(_agent_id: str):
        return None

    monkeypatch.setattr(agent_repo, "get_agent_by_agent_id", fake_get_agent)

    #Act
    response = client.post("/issues", json=issue_data)

    #Assert
    assert response.status_code == 400
    assert response.json() == {"detail": "Agent does not exist."}


def test_create_issue_staff_not_found(monkeypatch):

    #Arrange
    issue_data = {
        "agent_id": "AG999",
        "category": "MOBILE_DEVICE",
        "description": "Screen is broken",
        "registered_by": "EMP999",
    }

    def fake_get_agent(_agent_id: str):
        return {"id": 10, "branch_office_id": 20}

    def fake_get_staff_member(_employee_id: str):
        return None

    monkeypatch.setattr(agent_repo, "get_agent_by_agent_id", fake_get_agent)
    monkeypatch.setattr(staff_repo, "get_staff_by_employee_id", fake_get_staff_member)

    #Act
    response = client.post("/issues", json=issue_data)

    #Assert
    assert response.status_code == 400
    assert response.json() == {"detail": "Staff member does not exist."}


def test_create_issue_blank_description():

    #Arrange
    issue_data = {
        "agent_id": "AG999",
        "category": "MOBILE_DEVICE",
        "description": "  ",
        "registered_by": "EMP999",
    }

    #Act
    response = client.post("/issues", json=issue_data)

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_too_short"
