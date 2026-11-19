import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_unparticle_sentinel_posture():
    response = client.get("/api/security/unparticle-sentinel/posture")
    assert response.status_code == 200
    data = response.json()
    assert data["sentinel_id"] == "USIS-GEORGI-CONFORMAL-01"
    assert data["scaling_dimension_d_u"] == 1.35
    assert data["sidechannel_leakage_rejection_db"] <= -100.0
    assert data["active_detection_sectors"] >= 4

def test_unparticle_sentinel_quench():
    response = client.post(
        "/api/security/unparticle-sentinel/quench",
        json={"sector_id": "USIS-SECTOR-BANKS-ZAKS-01", "quench_intensity_gev": 0.05}
    )
    assert response.status_code == 200
    data = response.json()
    assert "USIS-QUENCH-" in data["quench_id"]
    assert data["sector_id"] == "USIS-SECTOR-BANKS-ZAKS-01"
    assert data["status"] == "CONFORMAL_UNPARTICLE_LEAKAGE_QUENCHED"
