import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_majorana_parity_posture():
    response = client.get("/api/security/majorana-parity-sentinel/posture")
    assert response.status_code == 200
    data = response.json()
    assert data["sentinel_id"] == "KITAEV-PARITY-SENTINEL-01"
    assert data["sidechannel_leakage_rejection_db"] <= -150.0
    assert data["status"] == "MAJORANA_PARITY_SENTINEL_ACTIVE"
    assert data["active_parity_sectors"] >= 4

def test_majorana_verify_parity():
    response = client.post("/api/security/majorana-parity-sentinel/verify-parity", json={
        "sector_id": "KITAEV-CHAIN-ZERO-MODE-ALPHA",
        "test_cycles": 1000
    })
    assert response.status_code == 200
    data = response.json()
    assert "KITAEV-VERIF-" in data["verification_id"]
    assert data["sector_id"] == "KITAEV-CHAIN-ZERO-MODE-ALPHA"
    assert data["fermion_parity"] == "+1"
    assert data["status"] == "FERMION_PARITY_VERIFIED_AND_SEALED"
