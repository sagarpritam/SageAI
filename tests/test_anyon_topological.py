import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_anyon_topological_telemetry():
    response = client.get("/api/infrastructure/anyon-topological/telemetry")
    assert response.status_code == 200
    data = response.json()
    assert data["bus_id"] == "FIBONACCI-ANYON-BUS-01"
    assert data["optical_bus_throughput_pbps"] >= 4800.0
    assert data["status"] == "FIBONACCI_ANYON_BUS_ACTIVE"
    assert data["active_fusion_channels"] >= 4

def test_anyon_topological_braid_fusion():
    response = client.post("/api/infrastructure/anyon-topological/braid-fusion", json={
        "channel_id": "FIBONACCI-FUSION-ALPHA",
        "braid_steps": 12
    })
    assert response.status_code == 200
    data = response.json()
    assert "FIBONACCI-FUSION-" in data["fusion_id"]
    assert data["channel_id"] == "FIBONACCI-FUSION-ALPHA"
    assert data["braid_steps"] == 12
    assert data["status"] == "TOPOLOGICAL_FUSION_BRAIDED"
