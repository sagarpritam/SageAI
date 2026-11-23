import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_axion_wilczek_posture_and_sectors():
    res = client.get(
        "/api/security/axion-wilczek-sentinel/posture"
    )
    assert res.status_code == 200
    data = res.json()
    assert data["sentinel_id"] == "AXION-WILCZEK-SENTINEL-01"
    assert data["sidechannel_leakage_rejection_db"] <= -162.0
    assert data["active_axion_sectors"] >= 4

    sec_res = client.get(
        "/api/security/axion-wilczek-sentinel/sectors"
    )
    assert sec_res.status_code == 200
    sectors = sec_res.json()
    assert len(sectors) >= 4
    assert any(s["sector_id"] == "WILCZEK-AXION-CORE-ALPHA" for s in sectors)


def test_axion_wilczek_clamping():
    payload = {
        "sector_id": "WILCZEK-AXION-CORE-ALPHA",
        "theta_angle_rad": 3.1416,
    }
    res = client.post(
        "/api/security/axion-wilczek-sentinel/clamp-axion",
        json=payload,
    )
    assert res.status_code == 200
    data = res.json()
    assert "AXION-CLAMP-" in data["clamp_id"]
    assert data["sector_id"] == "WILCZEK-AXION-CORE-ALPHA"
    assert data["boundary_invariance_stability"] >= 0.999999999
