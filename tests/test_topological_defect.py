import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_topological_defect_telemetry():
    response = client.get("/api/infrastructure/topological-defect/telemetry")
    assert response.status_code == 200
    data = response.json()
    assert data["bus_id"] == "TOPOLOGICAL-DEFECT-BUS-01"
    assert data["optical_bus_throughput_pbps"] >= 5000.0
    assert data["status"] == "KIBBLE_ZUREK_DEFECT_BUS_ACTIVE"
    assert data["active_defect_channels"] >= 4

def test_topological_defect_quench_flux():
    response = client.post("/api/infrastructure/topological-defect/quench-flux", json={
        "channel_id": "KIBBLE-ZUREK-QUENCH-ALPHA",
        "quench_time_ns": 1.25
    })
    assert response.status_code == 200
    data = response.json()
    assert "DEFECT-QUENCH-" in data["quench_id"]
    assert data["channel_id"] == "KIBBLE-ZUREK-QUENCH-ALPHA"
    assert data["quench_time_ns"] == 1.25
    assert data["status"] == "TOPOLOGICAL_DEFECT_QUENCHED"
