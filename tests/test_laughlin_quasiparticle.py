import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_laughlin_quasiparticle_telemetry_and_channels():
    res = client.get(
        "/api/infrastructure/laughlin-quasiparticle-bus/telemetry"
    )
    assert res.status_code == 200
    data = res.json()
    assert data["bus_id"] == "LAUGHLIN-ANYON-BUS-01"
    assert data["optical_bus_throughput_pbps"] >= 5600.0
    assert data["active_laughlin_channels"] >= 4

    ch_res = client.get(
        "/api/infrastructure/laughlin-quasiparticle-bus/channels"
    )
    assert ch_res.status_code == 200
    channels = ch_res.json()
    assert len(channels) >= 4
    assert any(c["channel_id"] == "LAUGHLIN-NU-ONE-THIRD-ALPHA" for c in channels)


def test_laughlin_quasiparticle_modulation():
    payload = {
        "channel_id": "LAUGHLIN-NU-ONE-THIRD-ALPHA",
        "braiding_phase_rad": 1.0472,
    }
    res = client.post(
        "/api/infrastructure/laughlin-quasiparticle-bus/modulate-laughlin",
        json=payload,
    )
    assert res.status_code == 200
    data = res.json()
    assert "LAUGHLIN-MOD-" in data["modulation_id"]
    assert data["channel_id"] == "LAUGHLIN-NU-ONE-THIRD-ALPHA"
    assert data["braiding_fidelity"] >= 0.9999999
