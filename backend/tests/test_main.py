# pyrefly: ignore [missing-import]
import pytest
from fastapi.testclient import TestClient
from main import app


def test_health_check():
    """Test the health check endpoint."""
    with TestClient(app) as client:
        response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert data["status"] == "ok"
    assert "model_loaded" in data
    assert data["model_loaded"] is False  


def test_predict_no_model():
    """Test prediction endpoint when model is not loaded (likely in CI/Test env)."""
    with TestClient(app) as client:
        response = client.post(
            "/predict",
            json={"abstract": "This is a test abstract."}
        )
    # main.py raises HTTP 500 when app.state.model is None
    assert response.status_code == 500
    assert "detail" in response.json()


def test_export_stub():
    """Test the export endpoint stub."""
    with TestClient(app) as client:
        response = client.post(
            "/export",
            json={"sentences": [], "format": "pdf"}
        )
    assert response.status_code == 200
    assert "message" in response.json()
