import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_khovanov_homology_posture_and_sectors():
    res = client.get("/api/security/khovanov-homology-sentinel/posture")
    assert res.status_code == 200
    data = res.json()
    assert data["sentinel_id"] == "KHOVANOV-HOMOLOGY-SENTINEL-01"
    assert data["braid_tampering_rejection_db"] <= -166.0
    assert data["active_khovanov_sectors"] >= 4

    sec_res = client.get("/api/security/khovanov-homology-sentinel/sectors")
    assert sec_res.status_code == 200
    sectors = sec_res.json()
    assert len(sectors) >= 4
    assert any(s["sector_id"] == "KHOVANOV-CORE-ALPHA" for s in sectors)


def test_khovanov_homology_clamp():
    payload = {
        "sector_id": "KHOVANOV-CORE-ALPHA",
        "crossing_mutation_rad": 0.7854,
    }
    res = client.post(
        "/api/security/khovanov-homology-sentinel/clamp-khovanov",
        json=payload,
    )
    assert res.status_code == 200
    data = res.json()
    assert "KHOVANOV-CLAMP-" in data["clamp_id"]
    assert data["sector_id"] == "KHOVANOV-CORE-ALPHA"
    assert data["reidemeister_stability"] >= 0.9999999
