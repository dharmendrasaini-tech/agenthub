from fastapi.testclient import TestClient
from datetime import datetime, timedelta, timezone 
import jwt
import pytest
from app.main import app
from app.repositories import users as user_repo
from app.security import hash_password, read_access_token, create_access_token
from app.config import settings

client = TestClient(app)


def test_login(monkeypatch):

    #Arrange
    fake_user = {
        "employee_id": "EMP001",
        "password_hash": hash_password("mango123"),
        "role": "ADMIN",
        "is_active": True,

    }

    def fake_get_user(_employee_id: str):
        return fake_user


    monkeypatch.setattr(user_repo, "get_user_by_employee_id", fake_get_user)

    #Act
    response = client.post("/auth/login", data={"username": "EMP001", "password": "mango123"})

    

    #Assert
    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"
    assert read_access_token(response.json()["access_token"]) == "EMP001"


def test_login_wrong_password(monkeypatch):

    #Arrange
    fake_user = {
        "employee_id": "EMP001",
        "password_hash": hash_password("mano123"),
        "role": "ADMIN",
        "is_active": True,
    }

    def fake_get_user(_employee_id: str):          
        return fake_user

    monkeypatch.setattr(user_repo, "get_user_by_employee_id", fake_get_user)  

    #Act
    response = client.post("/auth/login", data={"username": "EMP001", "password": "mango123"})

    #Assert
    assert response.status_code == 401
    assert response.json()["detail"] == "User id or password is incorrect."


def test_login_inactive_account(monkeypatch):

    #Arrange
    fake_user = {
        "employee_id": "EMP001",
        "password_hash": hash_password("mango123"),
        "role": "ADMIN",
        "is_active": False,
    }

    def fake_get_user(_employee_id: str):          
        return fake_user

    monkeypatch.setattr(user_repo, "get_user_by_employee_id", fake_get_user)  

    #Act
    response = client.post("/auth/login", data={"username": "EMP001", "password": "mango123"})

    #Assert
    assert response.status_code == 401
    assert response.json()["detail"] == "User id or password is incorrect."

    

def test_login_password_missing(monkeypatch):

    #Arrange


    #Act
    response = client.post("/auth/login", data={"username": "EMP999"})

    #Assert
    assert response.status_code == 422



def test_login_unknown_employee(monkeypatch):

    #Arrange


    def fake_get_user(_employee_id: str):          
        return None

    monkeypatch.setattr(user_repo, "get_user_by_employee_id", fake_get_user)  

    #Act
    response = client.post("/auth/login", data={"username": "EMP999", "password": "mango123"})

    #Assert
    assert response.status_code == 401
    assert response.json()["detail"] == "User id or password is incorrect."


def test_get_me(monkeypatch):

    #Arrange
    fake_user = {
        "employee_id": "EMP001",
        "full_name": "Karan Veer",
        "password_hash": "fake-hash",
        "role": "ADMIN",
        "is_active": True,
    }

    def fake_get_user(_employee_id: str):
        return fake_user

    monkeypatch.setattr(user_repo, "get_user_by_employee_id", fake_get_user)
    token = create_access_token("EMP001")

    #Act
    response = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})

    #Assert
    assert response.status_code == 200
    assert response.json() == {
        "employee_id": "EMP001",
        "full_name": "Karan Veer",
        "role": "ADMIN",
    }


def test_get_me_no_token():

    #Act
    response = client.get("/auth/me")

    #Assert
    assert response.status_code == 401
    assert response.json()["detail"] == "Not authenticated"


def test_get_me_expired_token(monkeypatch):

    #Arrange
    fake_user = {
        "employee_id": "EMP001",
        "full_name": "Karan Veer",
        "password_hash": "fake-hash",
        "role": "ADMIN",
        "is_active": True,
    }

    def fake_get_user(_employee_id: str):
        return fake_user

    monkeypatch.setattr(user_repo, "get_user_by_employee_id", fake_get_user)

    expired_at = datetime.now(timezone.utc) - timedelta(minutes=1)
    payload = {"sub": "EMP001", "exp": expired_at}
    token = jwt.encode(payload, settings.jwt_secret_key, algorithm="HS256")

    #Act
    response = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})

    #Assert
    assert response.status_code == 401
    assert response.json()["detail"] == "Please login again"


def test_get_me_changed_token(monkeypatch):

    #Arrange
    fake_user = {
        "employee_id": "EMP001",
        "full_name": "Karan Veer",
        "password_hash": "fake-hash",
        "role": "ADMIN",
        "is_active": True,
    }

    def fake_get_user(_employee_id: str):
        return fake_user

    monkeypatch.setattr(user_repo, "get_user_by_employee_id", fake_get_user)
    token = create_access_token("EMP001")

    #Act
    response = client.get("/auth/me", headers={"Authorization": f"Bearer {token}x"})

    #Assert
    assert response.status_code == 401
    assert response.json() == {"detail": "Please login again"}


def test_get_me_inactive_account(monkeypatch):

    #Arrange
    fake_user = {
        "employee_id": "EMP001",
        "full_name": "Karan Veer",
        "password_hash": "fake-hash",
        "role": "ADMIN",
        "is_active": False,
    }

    def fake_get_user(_employee_id: str):
        return fake_user

    monkeypatch.setattr(user_repo, "get_user_by_employee_id", fake_get_user)
    token = create_access_token("EMP001")

    #Act
    response = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})

    #Assert
    assert response.status_code == 401
    assert response.json() == {"detail": "Please login again"}


@pytest.mark.parametrize("path", ["/branches", "/agents", "/staff", "/issues"])
def test_list_no_token(path):

    # Act
    response = client.get(path)

    # Assert
    assert response.status_code == 401
    assert response.json() == {"detail": "Not authenticated"}


@pytest.mark.parametrize("role", ["OFFICER", "EXECUTIVE"])
def test_create_staff_not_admin(monkeypatch, role):

    #Arrange
    fake_user = {
        "employee_id": "EMP999",
        "full_name": "Ron Harris",
        "role": role,
        "is_active": True,
    }

    def fake_get_user(_employee_id: str):
        return fake_user

    monkeypatch.setattr(user_repo, "get_user_by_employee_id", fake_get_user)
    token = create_access_token("EMP999")

    #ACT
    response = client.post("/staff", json={}, headers={"Authorization": f"Bearer {token}"})

    #Assert
    assert response.status_code == 403
    assert response.json() == {"detail": "Only an admin can do this"}


@pytest.mark.parametrize("role", ["OFFICER", "EXECUTIVE"])
def test_update_staff_not_admin(monkeypatch, role):

    employee_id = "EMP999"

    #Arrange
    fake_user = {
        "employee_id": "EMP999",
        "full_name": "Ron Harris",
        "role": role,
        "is_active": True,
    }

    def fake_get_user(_employee_id: str):
        return fake_user

    monkeypatch.setattr(user_repo, "get_user_by_employee_id", fake_get_user)
    token = create_access_token("EMP999")

    #ACT
    response = client.patch(f"/staff/{employee_id}", json={}, headers={"Authorization": f"Bearer {token}"})

    #Assert
    assert response.status_code == 403
    assert response.json() == {"detail": "Only an admin can do this"} 



def test_change_staff_no_token():


    create_response = client.post("/staff", json={})
    update_response = client.patch("/staff/EMP999", json={})


    #Assert
    assert create_response.status_code == 401
    assert update_response.status_code == 401
