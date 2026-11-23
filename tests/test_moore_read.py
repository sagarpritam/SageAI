import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_moore_read_pfaffian_telemetry_and_channels():
    res = client.get(
        "/api/infrastructure/moore-read-pfaffian/telemetry"
    )
    assert res.status_code == 200
    data = res.json()
    assert data["bus_id"] == "MOORE-READ-BUS-01"
    assert data["optical_bus_throughput_pbps"] >= 5800.0
    assert data["active_pfaffian_channels"] >= 4

    ch_res = client.get(
        "/api/infrastructure/moore-read-pfaffian/channels"
    )
    assert ch_res.status_code == 200
    channels = ch_res.json()
    assert len(channels) >= 4
    assert any(c["channel_id"] == "PFAFFIAN-MAJORANA-ALPHA" for c in channels)


def test_moore_read_pfaffian_modulation():
    payload = {
        "channel_id": "PFAFFIAN-MAJORANA-ALPHA",
        "majorana_phase_rad": 0.7854,
    }
    res = client.post(
        "/api/infrastructure/moore-read-pfaffian/modulate-pfaffian",
        json=payload,
    )
    assert res.status_code == 200
    data = res.json()
    assert "MOORE-READ-MOD-" in data["modulation_id"]
    assert data["channel_id"] == "PFAFFIAN-MAJORANA-ALPHA"
    assert data["majorana_braiding_fidelity"] >= 0.9999999
