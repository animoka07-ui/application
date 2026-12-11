from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200

    data = response.json()

    assert data["application"] == "DevOps GitOps Demo"
    assert data["version"] == "1.1.0"
    assert data["message"] == "Hello! Application is running successfully."
    assert "timestamp" in data


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["application"] == "DevOps GitOps Demo"
    assert data["version"] == "1.1.0"
