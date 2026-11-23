import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_fukaya_category_telemetry_and_channels():
    res = client.get("/api/infrastructure/fukaya-category-bus/telemetry")
    assert res.status_code == 200
    data = res.json()
    assert data["bus_id"] == "FUKAYA-CATEGORY-BUS-01"
    assert data["optical_bus_throughput_pbps"] >= 6400.0
    assert data["active_fukaya_channels"] >= 4

    ch_res = client.get("/api/infrastructure/fukaya-category-bus/channels")
    assert ch_res.status_code == 200
    channels = ch_res.json()
    assert len(channels) >= 4
    assert any(c["channel_id"] == "FUKAYA-LAGRANGIAN-ALPHA" for c in channels)


def test_fukaya_category_modulation():
    payload = {
        "channel_id": "FUKAYA-LAGRANGIAN-ALPHA",
        "symplectic_flux_rad": 1.6180,
    }
    res = client.post(
        "/api/infrastructure/fukaya-category-bus/modulate-fukaya",
        json=payload,
    )
    assert res.status_code == 200
    data = res.json()
    assert "FUKAYA-MOD-" in data["modulation_id"]
    assert data["channel_id"] == "FUKAYA-LAGRANGIAN-ALPHA"
    assert data["maslov_fidelity"] >= 0.9999999
