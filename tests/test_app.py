import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Welcome to my DevOps CI/CD Pipeline Project!" in response.data


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.is_json
    assert response.json["status"] == "healthy"


def test_readiness(client):
    response = client.get("/ready")

    assert response.status_code == 200
    assert response.json["status"] == "ready"


def test_version(client, monkeypatch):
    monkeypatch.setenv("APP_VERSION", "1.0.0")
    monkeypatch.setenv("APP_ENV", "testing")

    response = client.get("/version")

    assert response.status_code == 200
    assert response.json["application"] == "devops-cicd-pipeline"
    assert response.json["version"] == "1.0.0"
    assert response.json["environment"] == "testing"


def test_invalid_endpoint(client):
    response = client.get("/invalid-endpoint")

    assert response.status_code == 404


def test_unsupported_method(client):
    response = client.post("/health")

    assert response.status_code == 405
