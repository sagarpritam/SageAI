import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_connes_spectral_posture_and_sectors():
    res = client.get("/api/security/connes-spectral-sentinel/posture")
    assert res.status_code == 200
    data = res.json()
    assert data["sentinel_id"] == "CONNES-SPECTRAL-SENTINEL-01"
    assert data["dixmier_trace_rejection_db"] <= -170.0
    assert data["active_spectral_sectors"] >= 4

    sec_res = client.get("/api/security/connes-spectral-sentinel/sectors")
    assert sec_res.status_code == 200
    sectors = sec_res.json()
    assert len(sectors) >= 4
    assert any(s["sector_id"] == "CONNES-SPECTRAL-CORE-ALPHA" for s in sectors)


def test_connes_spectral_clamp():
    payload = {
        "sector_id": "CONNES-SPECTRAL-CORE-ALPHA",
        "dirac_cutoff_rad": 0.618,
    }
    res = client.post(
        "/api/security/connes-spectral-sentinel/clamp-connes",
        json=payload,
    )
    assert res.status_code == 200
    data = res.json()
    assert "CONNES-CLAMP-" in data["clamp_id"]
    assert data["sector_id"] == "CONNES-SPECTRAL-CORE-ALPHA"
    assert data["cyclic_stability"] >= 0.9999999
