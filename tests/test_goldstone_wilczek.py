import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_goldstone_wilczek_posture_and_sectors():
    res = client.get("/api/security/goldstone-wilczek-sentinel/posture")
    assert res.status_code == 200
    data = res.json()
    assert data["sentinel_id"] == "GOLDSTONE-WILCZEK-SENTINEL-01"
    assert data["sidechannel_leakage_rejection_db"] <= -158.0
    assert data["active_baryon_sectors"] >= 4

    sec_res = client.get("/api/security/goldstone-wilczek-sentinel/sectors")
    assert sec_res.status_code == 200
    sectors = sec_res.json()
    assert len(sectors) >= 4
    assert any(s["sector_id"] == "GOLDSTONE-WILCZEK-CORE-ALPHA" for s in sectors)


def test_goldstone_wilczek_clamp():
    payload = {
        "sector_id": "GOLDSTONE-WILCZEK-CORE-ALPHA",
        "chiral_angle_rad": 1.5708,
    }
    res = client.post(
        "/api/security/goldstone-wilczek-sentinel/clamp-baryon", json=payload
    )
    assert res.status_code == 200
    data = res.json()
    assert "GW-CLAMP-" in data["clamp_id"]
    assert data["sector_id"] == "GOLDSTONE-WILCZEK-CORE-ALPHA"
    assert data["effective_rejection_db"] <= -158.0
