import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_jackiw_rebbi_posture_and_sectors():
    res = client.get("/api/security/jackiw-rebbi-sentinel/posture")
    assert res.status_code == 200
    data = res.json()
    assert data["sentinel_id"] == "JACKIW-REBBI-SENTINEL-01"
    assert data["sidechannel_leakage_rejection_db"] <= -156.0
    assert data["active_soliton_sectors"] >= 4

    sec_res = client.get("/api/security/jackiw-rebbi-sentinel/sectors")
    assert sec_res.status_code == 200
    sectors = sec_res.json()
    assert len(sectors) >= 4
    assert any(s["sector_id"] == "JACKIW-REBBI-ZERO-MODE-ALPHA" for s in sectors)


def test_jackiw_rebbi_clamp():
    payload = {
        "sector_id": "JACKIW-REBBI-ZERO-MODE-ALPHA",
        "soliton_displacement_nm": 0.05,
    }
    res = client.post(
        "/api/security/jackiw-rebbi-sentinel/clamp-soliton", json=payload
    )
    assert res.status_code == 200
    data = res.json()
    assert "JACKIW-CLAMP-" in data["clamp_id"]
    assert data["sector_id"] == "JACKIW-REBBI-ZERO-MODE-ALPHA"
    assert data["effective_rejection_db"] <= -156.0
