import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_spinor_bec_telemetry():
    response = client.get("/api/infrastructure/spinor-bec-magnon/telemetry")
    assert response.status_code == 200
    data = response.json()
    assert data["bus_id"] == "SPINOR-BEC-BUS-01"
    assert data["optical_bus_throughput_pbps"] >= 5200.0
    assert data["status"] == "SPINOR_BEC_MAGNON_BUS_ACTIVE"
    assert data["active_magnon_channels"] >= 4

def test_spinor_bec_modulate_magnon():
    response = client.post("/api/infrastructure/spinor-bec-magnon/modulate-magnon", json={
        "channel_id": "SPINOR-FERRO-ALPHA",
        "spin_stiffness_nj_m": 2.45
    })
    assert response.status_code == 200
    data = response.json()
    assert "SPINOR-MOD-" in data["modulation_id"]
    assert data["channel_id"] == "SPINOR-FERRO-ALPHA"
    assert data["spin_stiffness_nj_m"] == 2.45
    assert data["status"] == "MAGNON_SPIN_WAVE_MODULATED"
