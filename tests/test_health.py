from app.main import app
from fastapi.testclient import TestClient
import psycopg


def test_health_check():
    #Arrange
    client = TestClient(app)
    expected_response_json = {"status": "ok"}

    #Act
    response = client.get("/health")

    #Assert
    assert response.status_code == 200
    assert response.json() == expected_response_json


def test_health_check_db():

    #Arrange
    client = TestClient(app)
    expected_response_json = {"status": "ok", "database": "connected"}

    #Act
    response = client.get("/health/db")

    #Assert
    assert response.status_code == 200
    assert response.json() == expected_response_json


def test_health_check_db_returns_503_when_database_is_down(monkeypatch):
    #Arrange
    def fake_get_connection():
        raise psycopg.OperationalError("simulated: database is down")

    monkeypatch.setattr("app.routers.health.get_connection", fake_get_connection)

    client = TestClient(app)

    #Act
    response = client.get("/health/db")

    #Assert
    assert response.status_code == 503

    assert response.json() == {"detail": "Database unavailable"}



