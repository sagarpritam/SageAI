import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_lurie_topos_telemetry_and_channels():
    res = client.get("/api/infrastructure/lurie-topos-spectral-bus/telemetry")
    assert res.status_code == 200
    data = res.json()
    assert data["bus_id"] == "LURIE-TOPOS-BUS-01"
    assert data["optical_bus_throughput_pbps"] >= 7920.0
    assert data["homotopy_coherence_fidelity"] >= 0.999999999
    assert data["active_spectral_channels"] >= 4

    ch_res = client.get("/api/infrastructure/lurie-topos-spectral-bus/channels")
    assert ch_res.status_code == 200
    channels = ch_res.json()
    assert len(channels) >= 4
    assert any(c["channel_id"] == "SPECTRAL-STACK-E-INFINITY" for c in channels)


def test_lurie_topos_modulation():
    payload = {
        "channel_id": "SPECTRAL-STACK-E-INFINITY",
        "coherence_bias_rad": 1.618,
    }
    res = client.post(
        "/api/infrastructure/lurie-topos-spectral-bus/modulate-lurie", json=payload
    )
    assert res.status_code == 200
    data = res.json()
    assert "LURIE-MOD-" in data["modulation_id"]
    assert data["channel_id"] == "SPECTRAL-STACK-E-INFINITY"
    assert data["homotopy_fidelity"] >= 0.999999999
    assert data["status"] == "LURIE_SPECTRAL_MODULATED"
