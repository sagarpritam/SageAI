import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_kitaev_honeycomb_telemetry_and_channels():
    res = client.get(
        "/api/infrastructure/kitaev-honeycomb-bus/telemetry"
    )
    assert res.status_code == 200
    data = res.json()
    assert data["bus_id"] == "KITAEV-HONEYCOMB-BUS-01"
    assert data["optical_bus_throughput_pbps"] >= 6000.0
    assert data["active_kitaev_channels"] >= 4

    ch_res = client.get(
        "/api/infrastructure/kitaev-honeycomb-bus/channels"
    )
    assert ch_res.status_code == 200
    channels = ch_res.json()
    assert len(channels) >= 4
    assert any(c["channel_id"] == "KITAEV-DIRAC-CONE-ALPHA" for c in channels)


def test_kitaev_honeycomb_modulation():
    payload = {
        "channel_id": "KITAEV-DIRAC-CONE-ALPHA",
        "flux_bias_rad": 0.5236,
    }
    res = client.post(
        "/api/infrastructure/kitaev-honeycomb-bus/modulate-kitaev",
        json=payload,
    )
    assert res.status_code == 200
    data = res.json()
    assert "KITAEV-MOD-" in data["modulation_id"]
    assert data["channel_id"] == "KITAEV-DIRAC-CONE-ALPHA"
    assert data["itinerant_majorana_fidelity"] >= 0.9999999
