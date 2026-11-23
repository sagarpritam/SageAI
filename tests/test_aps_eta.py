import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_aps_eta_posture_and_sectors():
    res = client.get("/api/security/aps-eta-sentinel/posture")
    assert res.status_code == 200
    data = res.json()
    assert data["sentinel_id"] == "APS-ETA-SENTINEL-01"
    assert data["boundary_anomaly_rejection_db"] <= -168.0
    assert data["active_aps_sectors"] >= 4

    sec_res = client.get("/api/security/aps-eta-sentinel/sectors")
    assert sec_res.status_code == 200
    sectors = sec_res.json()
    assert len(sectors) >= 4
    assert any(s["sector_id"] == "APS-SPECTRAL-CORE-ALPHA" for s in sectors)


def test_aps_eta_clamp():
    payload = {
        "sector_id": "APS-SPECTRAL-CORE-ALPHA",
        "spectral_bias_rad": 0.7071,
    }
    res = client.post(
        "/api/security/aps-eta-sentinel/clamp-aps",
        json=payload,
    )
    assert res.status_code == 200
    data = res.json()
    assert "APS-CLAMP-" in data["clamp_id"]
    assert data["sector_id"] == "APS-SPECTRAL-CORE-ALPHA"
    assert data["aps_stability"] >= 0.9999999
