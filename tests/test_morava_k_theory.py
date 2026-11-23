import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_morava_k_theory_telemetry_and_channels():
    res = client.get("/api/infrastructure/morava-k-theory-bus/telemetry")
    assert res.status_code == 200
    data = res.json()
    assert data["bus_id"] == "MORAVA-K-THEORY-BUS-01"
    assert data["optical_bus_throughput_pbps"] >= 6600.0
    assert data["active_morava_channels"] >= 4

    ch_res = client.get("/api/infrastructure/morava-k-theory-bus/channels")
    assert ch_res.status_code == 200
    channels = ch_res.json()
    assert len(channels) >= 4
    assert any(c["channel_id"] == "MORAVA-K3-CHROMATIC-ALPHA" for c in channels)


def test_morava_k_theory_modulation():
    payload = {
        "channel_id": "MORAVA-K3-CHROMATIC-ALPHA",
        "formal_group_bias_rad": 1.4142,
    }
    res = client.post(
        "/api/infrastructure/morava-k-theory-bus/modulate-morava",
        json=payload,
    )
    assert res.status_code == 200
    data = res.json()
    assert "MORAVA-MOD-" in data["modulation_id"]
    assert data["channel_id"] == "MORAVA-K3-CHROMATIC-ALPHA"
    assert data["chromatic_fidelity"] >= 0.9999999
