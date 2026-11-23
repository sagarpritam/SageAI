import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_kontsevich_formality_posture_and_sectors():
    res = client.get("/api/security/kontsevich-formality-sentinel/posture")
    assert res.status_code == 200
    data = res.json()
    assert data["sentinel_id"] == "KONTSEVICH-FORMALITY-SENTINEL-01"
    assert data["spectral_formality_rejection_db"] <= -185.0
    assert data["active_formality_sectors"] >= 4

    sec_res = client.get("/api/security/kontsevich-formality-sentinel/sectors")
    assert sec_res.status_code == 200
    sectors = sec_res.json()
    assert len(sectors) >= 4
    assert any(s["sector_id"] == "KONTSEVICH-FORMALITY-CORE" for s in sectors)


def test_kontsevich_formality_clamp():
    payload = {
        "sector_id": "KONTSEVICH-FORMALITY-CORE",
        "formality_cutoff_rad": 0.31415,
    }
    res = client.post(
        "/api/security/kontsevich-formality-sentinel/clamp-kontsevich", json=payload
    )
    assert res.status_code == 200
    data = res.json()
    assert "KONTSEVICH-CLAMP-" in data["clamp_id"]
    assert data["sector_id"] == "KONTSEVICH-FORMALITY-CORE"
    assert data["effective_rejection_db"] <= -185.0
    assert data["status"] == "FORMALITY_DEFORMATION_CLAMPED"
