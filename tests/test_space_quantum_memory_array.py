from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_space_quantum_memory_posture():
    response = client.get("/api/security/space-quantum-memory/posture")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ORBITAL_QUANTUM_BUFFER_ACTIVE"
    assert data["optical_coherence_time_ms"] >= 1000.0
    assert data["photon_storage_fidelity_pct"] >= 98.0
    assert data["orbital_repeater_nodes"] >= 12


def test_space_quantum_memory_nodes():
    response = client.get("/api/security/space-quantum-memory/nodes")
    assert response.status_code == 200
    nodes = response.json()
    assert isinstance(nodes, list)
    assert len(nodes) >= 4
    first = nodes[0]
    assert "node_id" in first
    assert "fidelity_pct" in first


def test_space_quantum_memory_buffer_keys():
    response = client.post(
        "/api/security/space-quantum-memory/buffer-keys",
        json={"node_id": "sqm-node-leo-alpha", "key_bits": 4096},
    )
    assert response.status_code == 200
    receipt = response.json()
    assert receipt["success"] is True
    assert receipt["status"] == "ORBITAL_QUANTUM_BUFFER_LOCKED"
    assert receipt["buffered_bits"] == 4096
    assert "SQM-BUF-" in receipt["receipt_id"]
