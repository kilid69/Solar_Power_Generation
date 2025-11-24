import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    """Test health endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] in ["healthy", "degraded"]
    assert isinstance(data["model_loaded"], bool)

def test_predict_success():
    """Test successful prediction"""
    payload = {
        "TIME_DIFF": 4,
        "AMBIENT_TEMPERATURE": 26.5,
        "MODULE_TEMPERATURE": 24.42,
        "IRRADIATION": 0.0
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "DC_POWER" in data

def test_predict_invalid_data():
    """Test prediction with invalid data"""
    payload = {
        "TIME_DIFF": 4.3, # should be int
        "AMBIENT_TEMPERATURE": 26.5,
        "MODULE_TEMPERATURE": 24.42,
        "IRRADIATION": 0.0
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 422  # Validation error

def test_model_info():
    """Test model info endpoint"""
    response = client.get("/model_info")
    assert response.status_code == 200
    data = response.json()
    assert "model_name" in data
    assert "feature_columns" in data

def test_predict_missing_features():
    """Test prediction with missing feature (should use default)"""
    payload = {
        "TIME_DIFF": 4, # should be int
        "AMBIENT_TEMPERATURE": 26.5,
        # Missing module_temp and Irradiation
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 200  # Should still work with defaults
