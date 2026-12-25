import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.repositories import staff as staff_repo
import psycopg.errors


client = TestClient(app)

pytestmark = pytest.mark.usefixtures("logged_in")


def test_list_staff(monkeypatch):

    #Arrange
    expected_result = [{"id": 998, "employee_id": "EMP998", "full_name": "Ron Mendis", "role": "OFFICER"}, {"id": 999, "employee_id": "EMP999", "full_name": "Ron Harris", "role": "EXECUTIVE"}]

    def fake_get_all_staff():
        return expected_result

    monkeypatch.setattr(staff_repo, "get_all_staff", fake_get_all_staff)

    #Act
    response = client.get("/staff")

    #Assert
    assert response.status_code == 200
    assert response.json() == expected_result


def test_list_staff_return_empty_list(monkeypatch):

    #Arrange
    expected_result = []

    def fake_get_all_staff():
        return expected_result

    monkeypatch.setattr(staff_repo, "get_all_staff", fake_get_all_staff)

    #Act
    response = client.get("/staff")

    #Assert
    assert response.status_code == 200
    assert response.json() == expected_result


def test_get_staff(monkeypatch):

    #Arrange
    employee_id = "EMP999"

    expected_result = {"id": 999, "employee_id": "EMP999", "full_name": "Ron Mendis", "role": "OFFICER"}

    def fake_get_staff_by_employee_id(_employee_id: str):
        return expected_result

    monkeypatch.setattr(staff_repo, "get_staff_by_employee_id", fake_get_staff_by_employee_id)

    #Act
    response = client.get(f"/staff/{employee_id}")

    #Assert
    assert response.status_code == 200
    assert response.json() == expected_result


def test_get_staff_not_found(monkeypatch):

    #Arrange
    employee_id = "EMP999"

    def fake_get_staff_by_employee_id(_employee_id: str):
        return None

    monkeypatch.setattr(staff_repo, "get_staff_by_employee_id", fake_get_staff_by_employee_id)

    #Act
    response = client.get(f"/staff/{employee_id}")

    #Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Staff not found"}


def test_create_staff(monkeypatch):

    #Arrange
    payload = {"employee_id": "EMP999", "full_name": "Sujan Singh", "role": "EXECUTIVE"}

    expected_result = {"id": 999, "employee_id": "EMP999", "full_name": "Sujan Singh", "role": "EXECUTIVE"}

    def fake_insert_staff(_staff_data: dict):
        return expected_result

    monkeypatch.setattr(staff_repo, "insert_staff", fake_insert_staff)

    #Act
    response = client.post("/staff", json=payload)

    #Assert
    assert response.status_code == 201
    assert response.json() == expected_result


def test_create_staff_empty_body():

    #Arrange
    payload = {}

    #Act
    response = client.post("/staff", json=payload)

    #Assert
    assert response.status_code == 422
    errors = response.json()["detail"]

    assert [error["type"] for error in errors] == ["missing", "missing", "missing"]
    assert [error["loc"][1] for error in errors] == ["employee_id", "full_name", "role"]


def test_create_staff_employee_id_blank():

    #Arrange
    payload = {"employee_id": "  ", "full_name": "Sujan Singh", "role": "EXECUTIVE"}

    #Act
    response = client.post("/staff", json=payload)

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_too_short"


def test_create_staff_employee_id_not_str():

    #Arrange
    payload = {"employee_id": 12334, "full_name": "Sujan Singh", "role": "EXECUTIVE"}

    #Act
    response = client.post("/staff", json=payload)

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_type"


def test_create_staff_full_name_not_str():

    #Arrange
    payload = {"employee_id": "EMP999", "full_name": 1234, "role": "EXECUTIVE"}

    #Act
    response = client.post("/staff", json=payload)

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_type"


def test_create_staff_full_name_blank():

    #Arrange
    payload = {"employee_id": "EMP999", "full_name": "  ", "role": "EXECUTIVE"}

    #Act
    response = client.post("/staff", json=payload)

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_too_short"


def test_create_staff_role_invalid():

    #Arrange
    payload = {"employee_id": "EMP999", "full_name": "Surya Sen", "role": "MANAGER"}

    #Act
    response = client.post("/staff", json=payload)

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "literal_error"


def test_create_staff_duplicate_employee_id(monkeypatch):

    #Arrange
    payload = {"employee_id": "EMP999", "full_name": "Surya Sen", "role": "OFFICER"}

    def fake_insert_staff(_staff_data: dict):
        raise psycopg.errors.UniqueViolation()

    monkeypatch.setattr(staff_repo, "insert_staff", fake_insert_staff)

    #Act
    response = client.post("/staff", json=payload)

    #Assert
    assert response.status_code == 409
    assert response.json() == {"detail": "Employee id already exists."}


def test_update_staff(monkeypatch):
    #Arrange
    employee_id = "EMP999"
    payload = {"role": "OFFICER"}
    expected_result = {"id": 999, "employee_id": "EMP999", "full_name": "Surya Sen", "role": "OFFICER"}

    def fake_update_staff(employee_id: str, staff_data: dict):
        return expected_result

    monkeypatch.setattr(staff_repo, "update_staff", fake_update_staff)

    #Act
    response = client.patch(f"/staff/{employee_id}", json=payload)

    #Assert
    assert response.status_code == 200
    assert response.json() == expected_result


def test_update_staff_empty_body():
    #Arrange
    employee_id = "EMP999"
    payload = {}

    #Act
    response = client.patch(f"/staff/{employee_id}", json=payload)

    #Assert
    assert response.status_code == 400
    assert response.json() == {"detail": "No fields to update."}


def test_update_staff_full_name_blank():
    #Arrange
    employee_id = "EMP999"
    payload = {"full_name": " "}

    #Act
    response = client.patch(f"/staff/{employee_id}", json=payload)

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_too_short"


def test_update_staff_full_name_not_string():
    #Arrange
    employee_id = "EMP999"
    payload = {"full_name": 123}

    #Act
    response = client.patch(f"/staff/{employee_id}", json=payload)

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_type"


def test_update_staff_role_invalid():
    #Arrange
    employee_id = "EMP999"
    payload = {"role": "MANAGER"}

    #Act
    response = client.patch(f"/staff/{employee_id}", json=payload)

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "literal_error"


def test_update_staff_employee_id_sent():
    #Arrange
    employee_id = "EMP999"
    payload = {"employee_id": "EMP999"}

    #Act
    response = client.patch(f"/staff/{employee_id}", json=payload)

    #Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "extra_forbidden"


def test_update_staff_employee_id_not_found(monkeypatch):
    #Arrange
    employee_id = "EMP999"
    payload = {"role": "OFFICER"}

    def fake_update_staff_employee_id_not_found(employee_id: str, staff_data: dict):
        return None

    monkeypatch.setattr(staff_repo, "update_staff", fake_update_staff_employee_id_not_found)

    #Act
    response = client.patch(f"/staff/{employee_id}", json=payload)

    #Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Staff not found"}
