"""
Tests for Autonomous Post-Quantum Lattice Key Exchange Module (ML-KEM / ML-DSA).
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.security.post_quantum_lattice import pqc_lattice_engine


@pytest.fixture
def client():
    return TestClient(app)


def test_pqc_lattice_engine_list_and_metrics():
    pops = pqc_lattice_engine.list_pops()
    assert len(pops) == 5
    pop_ids = [p["pop_id"] for p in pops]
    assert "POP-US-EAST" in pop_ids
    assert "POP-EU-WEST" in pop_ids

    metrics = pqc_lattice_engine.get_metrics()
    assert metrics["quantum_safe_traffic_pct"] == 100.0
    assert metrics["hndl_risk_mitigation_pct"] == 100.0
    assert metrics["total_pqc_pops"] == 5
    assert "NIST FIPS 203 (ML-KEM)" in metrics["fips_standards_verified"]


def test_pqc_lattice_engine_rotation():
    res = pqc_lattice_engine.rotate_key("POP-US-EAST")
    assert res["status"] == "SUCCESS"
    receipt = res["receipt"]
    assert receipt["pop_id"] == "POP-US-EAST"
    assert "ENCAP-MLKEM-" in receipt["encapsulation_token"]
    assert receipt["hndl_resistance_status"] == "HNDL_EXFILTRATION_PREVENTED"
    assert receipt["ntt_transform_latency_us"] > 0


def test_pqc_lattice_api_endpoints(client):
    pops_resp = client.get("/api/security/pqc-lattice/pops")
    assert pops_resp.status_code == 200
    pops = pops_resp.json()
    assert len(pops) == 5

    metrics_resp = client.get("/api/security/pqc-lattice/metrics")
    assert metrics_resp.status_code == 200
    metrics = metrics_resp.json()
    assert metrics["global_status"] == "POST_QUANTUM_RESILIENT"

    rotate_resp = client.post("/api/security/pqc-lattice/rotate", json={"pop_id": "POP-EU-WEST"})
    assert rotate_resp.status_code == 200
    data = rotate_resp.json()
    assert data["status"] == "SUCCESS"
    assert data["receipt"]["pop_id"] == "POP-EU-WEST"
