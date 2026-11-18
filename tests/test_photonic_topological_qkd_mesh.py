from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_photonic_topological_qkd_posture():
    response = client.get("/api/security/photonic-topological-qkd/posture")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "CHIRAL_EDGE_STATE_BACKSCATTER_IMMUNE"
    assert data["key_generation_rate_gbps"] >= 30.0
    assert data["quantum_bit_error_rate_pct"] <= 1.0
    assert data["backscattering_suppression_db"] >= 50.0
    assert data["active_metropolitan_rings"] >= 4


def test_photonic_topological_qkd_waveguides():
    response = client.get("/api/security/photonic-topological-qkd/waveguides")
    assert response.status_code == 200
    waveguides = response.json()
    assert isinstance(waveguides, list)
    assert len(waveguides) >= 4
    first = waveguides[0]
    assert "waveguide_id" in first
    assert "key_rate_gbps" in first
    assert "qber_pct" in first


def test_photonic_topological_qkd_route():
    response = client.post(
        "/api/security/photonic-topological-qkd/route-key",
        json={"waveguide_id": "topo-guide-london-dc-01", "key_bits": 512},
    )
    assert response.status_code == 200
    receipt = response.json()
    assert receipt["success"] is True
    assert receipt["status"] == "TOPOLOGICAL_KEY_DISPATCHED"
    assert "TOPO-QKD-" in receipt["receipt_id"]
    assert receipt["session_key_bits"] == 512
