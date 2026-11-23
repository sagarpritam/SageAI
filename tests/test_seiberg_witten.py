import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_seiberg_witten_posture_and_sectors():
    res = client.get(
        "/api/security/seiberg-witten-sentinel/posture"
    )
    assert res.status_code == 200
    data = res.json()
    assert data["sentinel_id"] == "SEIBERG-WITTEN-SENTINEL-01"
    assert data["sidechannel_leakage_rejection_db"] <= -164.0
    assert data["active_sw_sectors"] >= 4

    sec_res = client.get(
        "/api/security/seiberg-witten-sentinel/sectors"
    )
    assert sec_res.status_code == 200
    sectors = sec_res.json()
    assert len(sectors) >= 4
    assert any(s["sector_id"] == "SEIBERG-WITTEN-CORE-ALPHA" for s in sectors)


def test_seiberg_witten_clamping():
    payload = {
        "sector_id": "SEIBERG-WITTEN-CORE-ALPHA",
        "spinc_flux_rad": 1.5708,
    }
    res = client.post(
        "/api/security/seiberg-witten-sentinel/clamp-monopole",
        json=payload,
    )
    assert res.status_code == 200
    data = res.json()
    assert "SW-CLAMP-" in data["clamp_id"]
    assert data["sector_id"] == "SEIBERG-WITTEN-CORE-ALPHA"
    assert data["sw_stability"] >= 0.999999999
