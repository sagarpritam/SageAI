import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_haag_kastler_telemetry_and_channels():
    res = client.get(
        "/api/infrastructure/haag-kastler-bus/telemetry"
    )
    assert res.status_code == 200
    data = res.json()
    assert data["bus_id"] == "HAAG-KASTLER-BUS-01"
    assert data["optical_bus_throughput_pbps"] >= 6200.0
    assert data["active_haag_channels"] >= 4

    ch_res = client.get(
        "/api/infrastructure/haag-kastler-bus/channels"
    )
    assert ch_res.status_code == 200
    channels = ch_res.json()
    assert len(channels) >= 4
    assert any(c["channel_id"] == "HAAG-CAUSAL-DIAMOND-ALPHA" for c in channels)


def test_haag_kastler_modulation():
    payload = {
        "channel_id": "HAAG-CAUSAL-DIAMOND-ALPHA",
        "diamond_volume_m3": 0.0125,
    }
    res = client.post(
        "/api/infrastructure/haag-kastler-bus/modulate-haag",
        json=payload,
    )
    assert res.status_code == 200
    data = res.json()
    assert "HAAG-MOD-" in data["modulation_id"]
    assert data["channel_id"] == "HAAG-CAUSAL-DIAMOND-ALPHA"
    assert data["microcausality_fidelity"] >= 0.9999999
