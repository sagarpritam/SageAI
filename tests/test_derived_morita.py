import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_derived_morita_telemetry_and_channels():
    res = client.get("/api/infrastructure/derived-morita-bus/telemetry")
    assert res.status_code == 200
    data = res.json()
    assert data["bus_id"] == "DERIVED-MORITA-BUS-01"
    assert data["optical_bus_throughput_pbps"] >= 7100.0
    assert data["shifted_symplectic_degree"] == -1
    assert data["active_derived_channels"] >= 4

    ch_res = client.get("/api/infrastructure/derived-morita-bus/channels")
    assert ch_res.status_code == 200
    channels = ch_res.json()
    assert len(channels) >= 4
    assert any(c["channel_id"] == "DERIVED-MORITA-ALPHA" for c in channels)


def test_derived_morita_modulation():
    payload = {
        "channel_id": "DERIVED-MORITA-ALPHA",
        "morita_bias_rad": 1.618,
    }
    res = client.post(
        "/api/infrastructure/derived-morita-bus/modulate-morita", json=payload
    )
    assert res.status_code == 200
    data = res.json()
    assert "MORITA-MOD-" in data["modulation_id"]
    assert data["channel_id"] == "DERIVED-MORITA-ALPHA"
    assert data["morita_fidelity"] >= 0.9999999
    assert data["status"] == "DERIVED_MORITA_MODULATED"
