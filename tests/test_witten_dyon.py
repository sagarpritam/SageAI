import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_witten_dyon_posture():
    response = client.get("/api/security/witten-dyon-sentinel/posture")
    assert response.status_code == 200
    data = response.json()
    assert data["sentinel_id"] == "WITTEN-DYON-SENTINEL-01"
    assert data["sidechannel_leakage_rejection_db"] <= -154.0
    assert data["status"] == "WITTEN_DYON_SENTINEL_ACTIVE"
    assert data["active_dyon_sectors"] >= 4

def test_witten_dyon_clamp():
    response = client.post("/api/security/witten-dyon-sentinel/clamp-dyon", json={
        "sector_id": "WITTEN-DYON-POLARIZATION-ALPHA",
        "axion_angle_rad": 3.14159
    })
    assert response.status_code == 200
    data = response.json()
    assert "DYON-CLAMP-" in data["clamp_id"]
    assert data["sector_id"] == "WITTEN-DYON-POLARIZATION-ALPHA"
    assert data["induced_dyon_charge_e"] == -0.5
    assert data["status"] == "DYON_CHARGE_CLAMPED_AND_SEALED"
