import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_chiral_abj_posture():
    response = client.get("/api/security/chiral-abj-sentinel/posture")
    assert response.status_code == 200
    data = response.json()
    assert data["sentinel_id"] == "CHIRAL-ABJ-SENTINEL-01"
    assert data["sidechannel_leakage_rejection_db"] <= -152.0
    assert data["status"] == "CHIRAL_ABJ_SENTINEL_ACTIVE"
    assert data["active_anomaly_sectors"] >= 4

def test_chiral_abj_clamp_anomaly():
    response = client.post("/api/security/chiral-abj-sentinel/clamp-anomaly", json={
        "sector_id": "ABJ-SPECTRAL-FLOW-ALPHA",
        "spectral_flow_cycles": 1000
    })
    assert response.status_code == 200
    data = response.json()
    assert "ABJ-CLAMP-" in data["clamp_id"]
    assert data["sector_id"] == "ABJ-SPECTRAL-FLOW-ALPHA"
    assert data["axial_charge_imbalance"] == 0.0
    assert data["status"] == "CHIRAL_ANOMALY_CLAMPED_AND_SEALED"
