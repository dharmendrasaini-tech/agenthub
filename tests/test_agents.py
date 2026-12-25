import pytest
from fastapi.testclient import TestClient
from app.repositories import agents as agent_repo
from app.main import app
import psycopg


client = TestClient(app)

pytestmark = pytest.mark.usefixtures("logged_in")


def test_list_agents(monkeypatch):

    # Arrange
    expected_response = [
        {"id": 1, "agent_id": "AG001", "full_name": "Ajay Shetty", "mobile_number": "9484737342", "branch_office_id": 1},
        {"id": 2, "agent_id": "AG009", "full_name": "Ajay Sharma", "mobile_number": "9484730042", "branch_office_id": 2},
    ]

    def fake_get_all_agents():
        return expected_response

    monkeypatch.setattr(agent_repo, "get_all_agents", fake_get_all_agents)

    # Act
    response = client.get("/agents")

    # Assert
    assert response.status_code == 200
    assert response.json() == expected_response


def test_list_agents_empty(monkeypatch):

    # Arrange
    expected_response = []

    def fake_get_all_agents():
        return expected_response

    monkeypatch.setattr(agent_repo, "get_all_agents", fake_get_all_agents)

    # Act
    response = client.get("/agents")

    # Assert
    assert response.status_code == 200
    assert response.json() == expected_response


def test_get_agent(monkeypatch):

    # Arrange
    agent_id = "AG001"
    expected_response = {"id": 1, "agent_id": "AG001", "full_name": "Ajay Shetty", "mobile_number": "9484737342", "branch_office_id": 1}

    def fake_get_agent_by_agent_id(_agent_id: str):
        return expected_response

    monkeypatch.setattr(agent_repo, "get_agent_by_agent_id", fake_get_agent_by_agent_id)

    # Act
    response = client.get(f"/agents/{agent_id}")

    # Assert
    assert response.status_code == 200
    assert response.json() == expected_response


def test_get_agent_missing(monkeypatch):

    # Arrange
    agent_id = "AG999"

    def fake_get_agent_by_agent_id(_agent_id: str):
        return None

    monkeypatch.setattr(agent_repo, "get_agent_by_agent_id", fake_get_agent_by_agent_id)

    # Act
    response = client.get(f"/agents/{agent_id}")

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Agent not found"}


def test_create_agent(monkeypatch):

    # Arrange
    payload = {"agent_id": "AG001", "full_name": "Rohan Khanna", "mobile_number": "9020202034", "branch_office_id": 2}

    expected_response = {"id": 1, "agent_id": "AG001", "full_name": "Rohan Khanna", "mobile_number": "9020202034", "branch_office_id": 2}

    def fake_insert_agent(_agent_data: dict):
        return expected_response

    monkeypatch.setattr(agent_repo, "insert_agent", fake_insert_agent)

    # Act
    response = client.post("/agents", json=payload)

    # Assert
    assert response.status_code == 201
    assert response.json() == expected_response


def test_create_agent_agent_id_not_string():

    # Arrange
    payload = {"agent_id": 123, "full_name": "Rohan Khanna", "mobile_number": "9020202034", "branch_office_id": 2}

    # Act
    response = client.post("/agents", json=payload)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_type"


def test_create_agent_agent_id_missing():

    # Arrange
    payload = {"full_name": "Rohan Khanna", "mobile_number": "9020202034", "branch_office_id": 2}

    # Act
    response = client.post("/agents", json=payload)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "missing"


def test_create_agent_agent_id_blank():

    # Arrange
    payload = {"agent_id": " ", "full_name": "Rohan Khanna", "mobile_number": "9020202034", "branch_office_id": 2}

    # Act
    response = client.post("/agents", json=payload)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_too_short"


def test_create_agent_full_name_blank():

    # Arrange
    payload = {"agent_id": "AG009", "full_name": "  ", "mobile_number": "9020202034", "branch_office_id": 2}

    # Act
    response = client.post("/agents", json=payload)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_too_short"


def test_create_agent_full_name_missing():

    # Arrange
    payload = {"agent_id": "AG009", "mobile_number": "9020202034", "branch_office_id": 2}

    # Act
    response = client.post("/agents", json=payload)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "missing"


def test_create_agent_full_name_not_string():

    # Arrange
    payload = {"agent_id": "AG009", "full_name": 234, "mobile_number": "9020202034", "branch_office_id": 2}

    # Act
    response = client.post("/agents", json=payload)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_type"


def test_create_agent_mobile_number_blank():

    # Arrange
    payload = {"agent_id": "AG009", "full_name": "Surya Kumar", "mobile_number": "  ", "branch_office_id": 2}

    # Act
    response = client.post("/agents", json=payload)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_pattern_mismatch"


def test_create_agent_mobile_number_missing():

    # Arrange
    payload = {"agent_id": "AG009", "full_name": "Surya Kumar", "branch_office_id": 2}

    # Act
    response = client.post("/agents", json=payload)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "missing"


def test_create_agent_mobile_number_invalid_format():

    # Arrange
    payload = {"agent_id": "AG009", "full_name": "Rohan Khanna", "mobile_number": "9020202", "branch_office_id": 2}

    # Act
    response = client.post("/agents", json=payload)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_pattern_mismatch"


def test_create_agent_branch_office_id_missing():

    # Arrange
    payload = {"agent_id": "AG009", "full_name": "Rohan Khanna", "mobile_number": "9020987202"}

    # Act
    response = client.post("/agents", json=payload)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "missing"


def test_create_agent_branch_office_id_zero():

    # Arrange
    payload = {"agent_id": "AG009", "full_name": "Rohit Sen", "mobile_number": "9020202034", "branch_office_id": 0}

    # Act
    response = client.post("/agents", json=payload)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "greater_than"


def test_create_agent_branch_office_id_not_int():

    # Arrange
    payload = {"agent_id": "AG009", "full_name": "Rohit Sen", "mobile_number": "9020202034", "branch_office_id": "abc"}

    # Act
    response = client.post("/agents", json=payload)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "int_parsing"


def test_create_agent_duplicate_agent_id(monkeypatch):

    # Arrange
    payload = {"agent_id": "AG001", "full_name": "Rohit Sen", "mobile_number": "9020202034", "branch_office_id": 2}

    def fake_insert_agent(_agent_data: dict):
        raise psycopg.errors.UniqueViolation()

    monkeypatch.setattr(agent_repo, "insert_agent", fake_insert_agent)

    # Act
    response = client.post("/agents", json=payload)

    # Assert
    assert response.status_code == 409
    assert response.json() == {"detail": "Agent id already exists."}


def test_create_agent_branch_office_not_found(monkeypatch):

    # Arrange
    payload = {"agent_id": "AG001", "full_name": "Rohit Sen", "mobile_number": "9020202034", "branch_office_id": 2}

    def fake_insert_agent(_agent_data: dict):
        raise psycopg.errors.ForeignKeyViolation()

    monkeypatch.setattr(agent_repo, "insert_agent", fake_insert_agent)

    # Act
    response = client.post("/agents", json=payload)

    # Assert
    assert response.status_code == 400
    assert response.json() == {"detail": "Branch office does not exist."}


def test_update_agent(monkeypatch):

    # Arrange
    agent_id = "AG001"
    payload = {"mobile_number": "9090909090"}
    expected_updated_agent = {"id": 1, "agent_id": "AG001", "full_name": "Rohit Sen", "mobile_number": "9090909090", "branch_office_id": 2}

    def fake_update_agent(_agent_id: str, _agent_data: dict):
        return expected_updated_agent

    monkeypatch.setattr(agent_repo, "update_agent", fake_update_agent)

    # Act
    response = client.patch(f"/agents/{agent_id}", json=payload)

    # Assert
    assert response.status_code == 200
    assert response.json() == expected_updated_agent


def test_update_agent_empty_body():

    # Arrange
    agent_id = "AG001"
    payload = {}

    # Act
    response = client.patch(f"/agents/{agent_id}", json=payload)

    # Assert
    assert response.status_code == 400
    assert response.json() == {"detail": "No fields to update."}


def test_update_agent_with_agent_id():

    # Arrange
    agent_id = "AG999"
    payload = {"agent_id": "AG001", "full_name": "Veer Saini"}

    # Act
    response = client.patch(f"/agents/{agent_id}", json=payload)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "extra_forbidden"


def test_update_agent_full_name_blank():

    # Arrange
    agent_id = "AG001"
    payload = {"full_name": " "}

    # Act
    response = client.patch(f"/agents/{agent_id}", json=payload)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_too_short"


def test_update_agent_full_name_null():

    # Arrange
    agent_id = "AG001"
    payload = {"full_name": None}

    # Act
    response = client.patch(f"/agents/{agent_id}", json=payload)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_type"


def test_update_agent_mobile_number_invalid_format():

    # Arrange
    agent_id = "AG001"
    payload = {"mobile_number": "93454"}

    # Act
    response = client.patch(f"/agents/{agent_id}", json=payload)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_pattern_mismatch"


def test_update_agent_branch_office_id_not_int():

    # Arrange
    agent_id = "AG001"
    payload = {"branch_office_id": "abc"}

    # Act
    response = client.patch(f"/agents/{agent_id}", json=payload)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "int_parsing"


def test_update_agent_branch_office_not_found(monkeypatch):

    # Arrange
    agent_id = "AG999"
    payload = {"branch_office_id": 99999}

    def fake_update_agent(_agent_id: str, _agent_data: dict):
        raise psycopg.errors.ForeignKeyViolation()

    monkeypatch.setattr(agent_repo, "update_agent", fake_update_agent)

    # Act
    response = client.patch(f"/agents/{agent_id}", json=payload)

    # Assert
    assert response.status_code == 400
    assert response.json()["detail"] == "Branch office does not exist."


def test_update_agent_branch_office_id_zero():

    # Arrange
    agent_id = "AG999"
    payload = {"branch_office_id": 0}

    # Act
    response = client.patch(f"/agents/{agent_id}", json=payload)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "greater_than"


def test_update_agent_agent_not_found(monkeypatch):

    # Arrange
    agent_id = "AG999"
    payload = {"full_name": "Rohit Singh"}

    def fake_update_agent(_agent_id: str, _agent_data: dict):
        return None

    monkeypatch.setattr(agent_repo, "update_agent", fake_update_agent)

    # Act
    response = client.patch(f"/agents/{agent_id}", json=payload)

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Agent not found"}
