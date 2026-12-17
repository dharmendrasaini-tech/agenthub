from fastapi.testclient import TestClient
from app.repositories import agents as agent_repo
from app.main import app


client = TestClient(app)


def test_list_agents(monkeypatch):

    #Arrange
    expected_response = [
        {"id": 1, "agent_id": "AG001", "full_name": "Ajay Shetty", "mobile_number": "9484737342", "branch_office_id": 1},
        {"id": 2, "agent_id": "AG009", "full_name": "Ajay Sharma", "mobile_number": "9484730042", "branch_office_id": 2},
    ]

    def fake_get_all_agents():
        return expected_response

    monkeypatch.setattr(agent_repo, "get_all_agents", fake_get_all_agents)

    #Act
    response = client.get("/agents")

    #Assert
    assert response.status_code == 200
    assert response.json() == expected_response


def test_list_agents_empty(monkeypatch):

    #Arrange
    expected_response = []

    def fake_get_all_agents():
        return expected_response

    monkeypatch.setattr(agent_repo, "get_all_agents", fake_get_all_agents)

    #Act
    response = client.get("/agents")

    #Assert
    assert response.status_code == 200
    assert response.json() == expected_response


def test_get_agent(monkeypatch):

    #Arrange
    agent_id = "AG001"
    expected_response = {"id": 1, "agent_id": "AG001", "full_name": "Ajay Shetty", "mobile_number": "9484737342", "branch_office_id": 1}

    def fake_get_agent_by_agent_id(_agent_id: str):
        return expected_response

    monkeypatch.setattr(agent_repo, "get_agent_by_agent_id", fake_get_agent_by_agent_id)

    #Act
    response = client.get(f"/agents/{agent_id}")

    #Assert
    assert response.status_code == 200
    assert response.json() == expected_response


def test_get_agent_missing(monkeypatch):

    #Arrange
    agent_id = "AG999"

    def fake_get_agent_by_agent_id(_agent_id: str):
        return None

    monkeypatch.setattr(agent_repo, "get_agent_by_agent_id", fake_get_agent_by_agent_id)

    #Act
    response = client.get(f"/agents/{agent_id}")

    #Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Agent not found"}
