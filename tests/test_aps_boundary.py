import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_aps_boundary_posture_and_sectors():
    res = client.get("/api/security/aps-boundary-sentinel/posture")
    assert res.status_code == 200
    data = res.json()
    assert data["sentinel_id"] == "APS-BOUNDARY-SENTINEL-01"
    assert data["eta_invariant_rejection_db"] <= -175.0
    assert data["active_boundary_sectors"] >= 4

    sec_res = client.get("/api/security/aps-boundary-sentinel/sectors")
    assert sec_res.status_code == 200
    sectors = sec_res.json()
    assert len(sectors) >= 4
    assert any(s["sector_id"] == "APS-BOUNDARY-ALPHA" for s in sectors)


def test_aps_boundary_clamp():
    payload = {
        "sector_id": "APS-BOUNDARY-ALPHA",
        "spectral_cutoff_rad": 0.31415,
    }
    res = client.post(
        "/api/security/aps-boundary-sentinel/clamp-boundary", json=payload
    )
    assert res.status_code == 200
    data = res.json()
    assert "APS-CLAMP-" in data["clamp_id"]
    assert data["sector_id"] == "APS-BOUNDARY-ALPHA"
    assert data["effective_rejection_db"] <= -175.0
    assert data["status"] == "BOUNDARY_ETA_CLAMPED"
