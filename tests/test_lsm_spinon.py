import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_lsm_spinon_telemetry_and_channels():
    res = client.get("/api/infrastructure/lsm-spinon-bus/telemetry")
    assert res.status_code == 200
    data = res.json()
    assert data["bus_id"] == "LSM-SPINON-BUS-01"
    assert data["optical_bus_throughput_pbps"] >= 5400.0
    assert data["active_spinon_channels"] >= 4

    ch_res = client.get("/api/infrastructure/lsm-spinon-bus/channels")
    assert ch_res.status_code == 200
    channels = ch_res.json()
    assert len(channels) >= 4
    assert any(c["channel_id"] == "LSM-SPINON-EXCITATION-ALPHA" for c in channels)


def test_lsm_spinon_modulation():
    payload = {
        "channel_id": "LSM-SPINON-EXCITATION-ALPHA",
        "spinon_momentum_k_rad": 1.5708,
    }
    res = client.post(
        "/api/infrastructure/lsm-spinon-bus/modulate-spinon", json=payload
    )
    assert res.status_code == 200
    data = res.json()
    assert "LSM-MOD-" in data["modulation_id"]
    assert data["channel_id"] == "LSM-SPINON-EXCITATION-ALPHA"
    assert data["excitation_fidelity"] >= 0.9999999
