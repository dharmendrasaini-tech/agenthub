from app.main import app
from fastapi.testclient import TestClient


def test_health_check():

    #Arrange
    client = TestClient(app)
    expected_response_json = {"status": "ok"}

    #Act
    response = client.get("/health")

    #Assert
    assert response.status_code == 200
    assert response.json() == expected_response_json


