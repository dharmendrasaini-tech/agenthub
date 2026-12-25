from fastapi.testclient import TestClient

from app.main import app
from app.repositories import users as user_repo
from app.security import hash_password, read_access_token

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