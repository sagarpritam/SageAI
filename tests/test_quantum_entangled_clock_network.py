from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_quantum_entangled_clock_posture():
    response = client.get("/api/security/quantum-entangled-clock/posture")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "OPTICAL_COMB_ENTANGLEMENT_LOCKED"
    assert data["systematic_frequency_uncertainty"] <= 1e-17
    assert data["femtosecond_timing_jitter_fs"] <= 20.0
    assert data["active_optical_lattice_nodes"] >= 4
    assert data["satellite_free_space_optical_links"] >= 8


def test_quantum_entangled_clock_nodes():
    response = client.get("/api/security/quantum-entangled-clock/nodes")
    assert response.status_code == 200
    nodes = response.json()
    assert isinstance(nodes, list)
    assert len(nodes) >= 4
    first = nodes[0]
    assert "node_id" in first
    assert "optical_freq_thz" in first
    assert "allen_deviation_1s" in first


def test_quantum_entangled_clock_sync():
    response = client.post(
        "/api/security/quantum-entangled-clock/synchronize-mesh",
        json={"node_id": "clock-node-boulder-nist", "target_geoid_height_mm": 1.5},
    )
    assert response.status_code == 200
    receipt = response.json()
    assert receipt["success"] is True
    assert receipt["status"] == "OPTICAL_COMB_SYNCHRONIZED"
    assert "OPT-CLK-" in receipt["receipt_id"]
    assert receipt["target_geoid_height_mm"] == 1.5
