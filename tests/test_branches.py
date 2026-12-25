import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.repositories import branches as branch_repo
from app.repositories import agents as agent_repo
import psycopg


client = TestClient(app)

pytestmark = pytest.mark.usefixtures("logged_in")


def test_list_branches(monkeypatch):

    #Arrange
    expected_response = [{"id": 1, "branch_code": "JPR", "branch_name": "Jaipur"}]


    def fake_get_all():
        return expected_response

    monkeypatch.setattr(branch_repo, "get_all_branches", fake_get_all)
    #Act

    response = client.get("/branches")

    #Assert
    assert response.status_code == 200
    assert response.json() == expected_response


def test_list_branches_empty(monkeypatch):

    #Arrange
    def fake_get_all_branches_empty():
        return []

    monkeypatch.setattr(branch_repo, "get_all_branches", fake_get_all_branches_empty)

    #Act
    response = client.get("/branches")

    #Assert
    assert response.status_code == 200
    assert response.json() == []


def test_get_branch(monkeypatch):

    expected_response = {"id": 1, "branch_code": "JPR", "branch_name": "Jaipur"}
    branch_id = 1

    #Arrange
    def fake_get_branch(branch_id):
        return expected_response

    monkeypatch.setattr(branch_repo, "get_branch_by_id", fake_get_branch)

    #Act
    response = client.get(f"/branches/{branch_id}")

    #Assert
    assert response.status_code == 200
    assert response.json() == expected_response


def test_get_branch_invalid_id():
    #abc cant be converted to int
    response = client.get("/branches/abc")

    assert response.status_code == 422
    body = response.json()
    first_error = body["detail"][0]
    assert first_error["type"] == "int_parsing"


def test_get_branch_non_positive_id():

    response = client.get("/branches/0")

    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "greater_than"


def test_get_branch_missing(monkeypatch):

    branch_id = 999

    #Arrange
    def get_branch_missing_fake(branch_id: int):
        return None

    monkeypatch.setattr(branch_repo, "get_branch_by_id", get_branch_missing_fake)

    #Act
    response = client.get(f"/branches/{branch_id}")
    #Assert
    assert response.status_code == 404


def test_create_branch(monkeypatch):

    expected_response = {"id": 1, "branch_code": "JPR", "branch_name": "Jaipur"}
    payload = {"branch_code": "JPR", "branch_name": "Jaipur"}

    def fake_insert_branch(branch_data: dict):
        return expected_response


    monkeypatch.setattr(branch_repo, "insert_branch", fake_insert_branch)


    response = client.post("/branches", json=payload)

    assert response.status_code == 201
    assert response.json() == expected_response


def test_create_branch_missing_branch_code():

    #Arrange
    payload = {"branch_name": "Jaipur"}

    response = client.post("/branches", json=payload)

    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "missing"


def test_create_branch_missing_branch_name():

    #Arrange
    payload = {"branch_code": "JPR"}

    response = client.post("/branches", json=payload)

    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "missing"


def test_create_branch_blank_branch_name():

    #Arrange
    payload = {"branch_code": "JPR", "branch_name": "  "}

    response = client.post("/branches", json=payload)

    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_too_short"


def test_create_branch_blank_branch_code():

    #Arrange
    payload = {"branch_code": "  ", "branch_name": "Jaipur"}

    response = client.post("/branches", json=payload)

    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_too_short"


def test_create_branch_duplicate_branch_code(monkeypatch):

    payload = {"branch_code": "JPR", "branch_name": "Jaipur"}

    def fake_insert_branch(branch_data: dict):
        raise psycopg.errors.UniqueViolation()

    monkeypatch.setattr(branch_repo, "insert_branch", fake_insert_branch)

    response = client.post("/branches", json=payload)

    assert response.status_code == 409
    assert response.json()["detail"] == "Branch code already exists."


def test_update_branch(monkeypatch):

    #Arrange

    branch_id = 1
    payload = {"branch_name": "NOIDA"}

    expected_response = {"id": 1, "branch_code": "NOI", "branch_name": "NOIDA"}

    def fake_update_branch(_branch_id: int, _branch_data: dict):
        return expected_response

    monkeypatch.setattr(branch_repo, "update_branch", fake_update_branch)

    #Act

    response = client.patch(f"/branches/{branch_id}", json=payload)

    #Assert

    assert response.status_code == 200
    assert response.json() == expected_response


def test_update_branch_invalid_id():

    #Arrange
    branch_id = "abc"
    payload = {"branch_name": "Jaipur"}

    #Act
    response = client.patch(f"/branches/{branch_id}", json=payload)

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "int_parsing"


def test_update_branch_non_positive_id():

    #Arrange
    branch_id = 0
    payload = {"branch_name": "Jaipur"}

    #Act
    response = client.patch(f"/branches/{branch_id}", json=payload)

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "greater_than"


def test_update_branch_missing_branch_name():

    #Arrange
    branch_id = 1
    payload = {}

    #Act
    response = client.patch(f"/branches/{branch_id}", json=payload)

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "missing"


def test_update_branch_empty_branch_name():

    #Arrange
    branch_id = 1
    payload = {"branch_name": " "}

    #Act
    response = client.patch(f"/branches/{branch_id}", json=payload)

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_too_short"


def test_update_branch_with_branch_code():

    #Arrange
    branch_id = 1
    payload = {"branch_code": "JPR", "branch_name": "Jaipur"}

    #Act
    response = client.patch(f"/branches/{branch_id}", json=payload)

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "extra_forbidden"


def test_update_branch_missing(monkeypatch):

    #Arrange
    branch_id = 999
    payload = {"branch_name": "London"}

    def fake_update_branch(_branch_id: int, _branch_data: dict):
        return None

    monkeypatch.setattr(branch_repo, "update_branch", fake_update_branch)

    #Act

    response = client.patch(f"/branches/{branch_id}", json=payload)

    #Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Branch not found"}


def test_list_agents_by_branch_id(monkeypatch):

    #Arrange
    branch_id = 9999

    expected_list = [{"id": 50, "agent_id": "AG011", "full_name": "Rohit Sen", "mobile_number": "9090909090", "branch_office_id": 9999}, {"id": 52, "agent_id": "AG012", "full_name": "Rohit Shorya", "mobile_number": "9090900000", "branch_office_id": 9999}]

    def fake_get_branch_by_id(_branch_id: int):
        return {"id": 9999, "branch_code": "TST", "branch_name": "Test Branch"}

    monkeypatch.setattr(branch_repo, "get_branch_by_id", fake_get_branch_by_id)

    def fake_get_agents_by_branch_id(_branch_id: int):
        return expected_list

    monkeypatch.setattr(agent_repo, "get_agents_by_branch_id", fake_get_agents_by_branch_id)

    #Act
    response = client.get(f"/branches/{branch_id}/agents")

    #Assert
    assert response.status_code == 200
    assert response.json() == expected_list


def test_list_agents_by_branch_id_not_int():

    #Arrange
    branch_id = "abc"

    #Act
    response = client.get(f"/branches/{branch_id}/agents")

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "int_parsing"


def test_list_agents_by_branch_id_zero():

    #Arrange
    branch_id = 0

    #Act
    response = client.get(f"/branches/{branch_id}/agents")

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "greater_than"


def test_list_agents_by_branch_id_branch_not_found(monkeypatch):

    #Arrange
    branch_id = 999

    def fake_get_branch_by_id(_branch_id: int):
        return None

    monkeypatch.setattr(branch_repo, "get_branch_by_id", fake_get_branch_by_id)

    #Act
    response = client.get(f"/branches/{branch_id}/agents")

    #Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Branch not found"}


def test_list_agents_by_branch_id_no_agents(monkeypatch):

    #Arrange
    branch_id = 9999

    def fake_get_branch_by_id(_branch_id: int):
        return {"id": 9999, "branch_code": "TST", "branch_name": "Test Branch"}

    monkeypatch.setattr(branch_repo, "get_branch_by_id", fake_get_branch_by_id)

    def fake_get_agents_by_branch_id(_branch_id: int):
        return []

    monkeypatch.setattr(agent_repo, "get_agents_by_branch_id", fake_get_agents_by_branch_id)

    #Act
    response = client.get(f"/branches/{branch_id}/agents")

    #Assert
    assert response.status_code == 200
    assert response.json() == []
