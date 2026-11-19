import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_axion_string_backbone_telemetry():
    response = client.get("/api/infrastructure/axion-string-backbone/telemetry")
    assert response.status_code == 200
    data = response.json()
    assert data["backbone_id"] == "ASNB-TOPOLOGICAL-STRING-01"
    assert data["domain_wall_number_n_dw"] == 1
    assert data["network_throughput_petabits_per_sec"] >= 1000.0
    assert data["active_resonators"] >= 4

def test_axion_string_backbone_resonate():
    response = client.post(
        "/api/infrastructure/axion-string-backbone/resonate",
        json={"resonator_id": "ASNB-RES-KIBBLE-ALPHA", "frequency_ghz": 245.0}
    )
    assert response.status_code == 200
    data = response.json()
    assert "ASNB-RES-" in data["resonance_id"]
    assert data["resonator_id"] == "ASNB-RES-KIBBLE-ALPHA"
    assert data["status"] == "AXION_DOMAIN_WALL_RESONANCE_OPTIMAL"
