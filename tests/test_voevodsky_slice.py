import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_voevodsky_slice_telemetry_and_channels():
    res = client.get("/api/infrastructure/voevodsky-slice-bus/telemetry")
    assert res.status_code == 200
    data = res.json()
    assert data["bus_id"] == "VOEVODSKY-SLICE-BUS-01"
    assert data["optical_bus_throughput_pbps"] >= 6800.0
    assert data["active_slice_channels"] >= 4

    ch_res = client.get("/api/infrastructure/voevodsky-slice-bus/channels")
    assert ch_res.status_code == 200
    channels = ch_res.json()
    assert len(channels) >= 4
    assert any(c["channel_id"] == "VOEVODSKY-SLICE-ALPHA" for c in channels)


def test_voevodsky_slice_modulation():
    payload = {
        "channel_id": "VOEVODSKY-SLICE-ALPHA",
        "slice_weight_bias_rad": 1.4142,
    }
    res = client.post(
        "/api/infrastructure/voevodsky-slice-bus/modulate-slice",
        json=payload,
    )
    assert res.status_code == 200
    data = res.json()
    assert "SLICE-MOD-" in data["modulation_id"]
    assert data["channel_id"] == "VOEVODSKY-SLICE-ALPHA"
    assert data["motivic_fidelity"] >= 0.9999999
