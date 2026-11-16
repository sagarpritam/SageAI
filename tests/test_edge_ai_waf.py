"""
Tests for In-Line Edge AI WAF & Zero-Day AST Defense Engine.
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.security.edge_ai_waf import edge_ai_waf_engine


@pytest.fixture
def client():
    return TestClient(app)


def test_edge_waf_engine_list_and_metrics():
    rules = edge_ai_waf_engine.list_rules()
    assert len(rules) == 5
    categories = [r["category"] for r in rules]
    assert "SQL_INJECTION" in categories
    assert "PROMPT_INJECTION" in categories

    metrics = edge_ai_waf_engine.get_metrics()
    assert metrics["ast_grammar_accuracy_pct"] > 99.0
    assert metrics["average_inspection_latency_us"] < 100.0


def test_edge_waf_engine_fuzz():
    res = edge_ai_waf_engine.simulate_fuzz_payload("SQLI_POLYGLOT")
    assert res["status"] == "SUCCESS"
    receipt = res["receipt"]
    assert receipt["decision"] == "BLOCKED_AT_EDGE_XDP"
    assert receipt["ebpf_action"] == "XDP_DROP_WITH_RESET"
    assert receipt["inspection_latency_us"] > 0


def test_edge_waf_api_endpoints(client):
    rules_resp = client.get("/api/security/edge-waf/rules")
    assert rules_resp.status_code == 200
    assert len(rules_resp.json()) == 5

    met_resp = client.get("/api/security/edge-waf/metrics")
    assert met_resp.status_code == 200
    assert met_resp.json()["ebpf_xdp_offload_status"] == "HARDWARE_NIC_OFFLOAD_ACTIVE"

    fuzz_resp = client.post("/api/security/edge-waf/fuzz", json={"payload_type": "PROMPT_INJECTION"})
    assert fuzz_resp.status_code == 200
    data = fuzz_resp.json()
    assert data["status"] == "SUCCESS"
    assert data["receipt"]["payload_type"] == "PROMPT_INJECTION"
