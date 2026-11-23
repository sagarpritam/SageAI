import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_tknn_chern_posture_and_sectors():
    res = client.get(
        "/api/security/tknn-chern-sentinel/posture"
    )
    assert res.status_code == 200
    data = res.json()
    assert data["sentinel_id"] == "TKNN-CHERN-SENTINEL-01"
    assert data["sidechannel_leakage_rejection_db"] <= -160.0
    assert data["active_chern_sectors"] >= 4

    sec_res = client.get(
        "/api/security/tknn-chern-sentinel/sectors"
    )
    assert sec_res.status_code == 200
    sectors = sec_res.json()
    assert len(sectors) >= 4
    assert any(s["sector_id"] == "TKNN-FIRST-CHERN-ALPHA" for s in sectors)


def test_tknn_chern_clamping():
    payload = {
        "sector_id": "TKNN-FIRST-CHERN-ALPHA",
        "chern_flux_rad": 1.5708,
    }
    res = client.post(
        "/api/security/tknn-chern-sentinel/clamp-chern",
        json=payload,
    )
    assert res.status_code == 200
    data = res.json()
    assert "TKNN-CLAMP-" in data["clamp_id"]
    assert data["sector_id"] == "TKNN-FIRST-CHERN-ALPHA"
    assert data["chern_stability"] >= 0.999999999
