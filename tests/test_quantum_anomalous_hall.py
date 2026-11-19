import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_quantum_anomalous_hall_posture():
    response = client.get("/api/security/quantum-anomalous-hall/posture")
    assert response.status_code == 200
    data = response.json()
    assert data["switch_id"] == "QAHS-CHERN-INSULATOR-01"
    assert data["chern_number"] == 1
    assert data["quantized_hall_conductance_e2_over_h"] == 1.0
    assert data["longitudinal_resistance_ohms"] == 0.0
    assert data["active_edge_channels"] >= 4

def test_quantum_anomalous_hall_commutate():
    response = client.post(
        "/api/security/quantum-anomalous-hall/commutate",
        json={"channel_id": "QAHS-CHANNEL-CHIRAL-01", "throughput_boost_gbps": 300.0}
    )
    assert response.status_code == 200
    data = response.json()
    assert "QAHS-COMM-" in data["commutation_id"]
    assert data["channel_id"] == "QAHS-CHANNEL-CHIRAL-01"
    assert data["status"] == "CHIRAL_EDGE_COMMUTATED_ZERO_RESISTANCE"
