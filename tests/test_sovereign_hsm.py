"""
Tests for Multi-Cloud Sovereign HSM Remote Quorum & Zeroization Protocol.
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.security.sovereign_hsm_quorum import sovereign_hsm_engine


@pytest.fixture
def client():
    return TestClient(app)


def test_sovereign_hsm_list_and_metrics():
    nodes = sovereign_hsm_engine.list_nodes()
    assert len(nodes) == 5
    providers = [n["provider"] for n in nodes]
    assert any("AWS" in p for p in providers)
    assert any("Google" in p for p in providers)

    metrics = sovereign_hsm_engine.get_metrics()
    assert metrics["quorum_threshold_required"] == "3 of 5 (m-of-n Shamir)"
    assert metrics["zeroization_latency_sla_ms"] == 15.0


def test_sovereign_hsm_zeroize():
    res = sovereign_hsm_engine.execute_zeroization_panic_wipe("CISO-TEST-SUITE")
    assert res["status"] == "SUCCESS"
    receipt = res["receipt"]
    assert receipt["shredded_shards_count"] == 5
    assert receipt["execution_duration_ms"] < 15.0


def test_sovereign_hsm_api_endpoints(client):
    nodes_resp = client.get("/api/security/sovereign-hsm/nodes")
    assert nodes_resp.status_code == 200
    assert len(nodes_resp.json()) == 5

    met_resp = client.get("/api/security/sovereign-hsm/metrics")
    assert met_resp.status_code == 200
    assert "QUORUM" in met_resp.json()["quorum_status"]

    wipe_resp = client.post("/api/security/sovereign-hsm/zeroize", json={"operator": "API-CISO"})
    assert wipe_resp.status_code == 200
    assert wipe_resp.json()["status"] == "SUCCESS"
