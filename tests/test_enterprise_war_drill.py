"""
Pytest suite for SageAI Autonomous Red Team vs. Blue Team Enterprise War Drills.
Asserts WAF clamp latency <= 0.20ms, AST AutoFix diff generation, Merkle ledger sealing,
and FastAPI endpoint contracts.
"""

import ast
import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.simulation.redteam_blueteam_orchestrator import (
    ENTERPRISE_PILOT_DOMAINS,
    EnterpriseWarDrillOrchestrator,
    war_drill_orchestrator,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_pilot_targets_listing():
    """Verify that all 4 active enterprise pilot domains are configured."""
    targets = war_drill_orchestrator.get_pilot_targets()
    assert len(targets) == 4
    domains = {t["domain"] for t in targets}
    expected = {
        "apex-securities.io",
        "nexusbiohealth.com",
        "hyperscale.dev",
        "vanguard-aero.def",
    }
    assert domains == expected

    total_arr = sum(t["arr_usd"] for t in targets)
    assert total_arr == 840000


@pytest.mark.asyncio
async def test_single_domain_war_drill():
    """Test drill execution on a single domain asserting WAF clamp & AST AutoFix."""
    orchestrator = EnterpriseWarDrillOrchestrator()
    result = await orchestrator.execute_drill(target_domain="apex-securities.io")

    assert result["overall_status"] == "SUCCESS_ALL_ASSERTIONS_VERIFIED"
    assert result["total_domains_tested"] == 1
    assert result["waf_clamp_assertion_passed"] is True
    assert result["mean_waf_clamp_latency_ms"] <= 0.20
    assert result["ast_autofix_assertion_passed"] is True

    domain_res = result["domain_results"][0]
    assert domain_res["domain"] == "apex-securities.io"
    assert domain_res["waf_clamp_latency_ms"] <= 0.20
    assert domain_res["containment_ratio"] == 1.0
    assert domain_res["human_downtime_seconds"] == 0.0
    assert "--- a/services/apex_securities_io/handlers.py" in domain_res["ast_unified_diff"]
    assert domain_res["merkle_block_hash"] is not None
    assert len(domain_res["stages"]) == 5


@pytest.mark.asyncio
async def test_all_domains_war_drill_assertions():
    """Test full-spectrum drill across all 4 enterprise accounts."""
    orchestrator = EnterpriseWarDrillOrchestrator()
    result = await orchestrator.execute_drill(target_domain="all")

    assert result["overall_status"] == "SUCCESS_ALL_ASSERTIONS_VERIFIED"
    assert result["total_domains_tested"] == 4
    assert result["total_arr_protected_usd"] == 840000
    assert result["waf_clamp_assertion_passed"] is True
    assert result["mean_waf_clamp_latency_ms"] <= 0.20
    assert result["ast_autofix_assertion_passed"] is True
    assert result["containment_ratio"] == 1.0
    assert result["human_downtime_seconds"] == 0.0

    for d in result["domain_results"]:
        assert d["waf_clamp_latency_ms"] <= 0.20
        assert d["ast_autofix_assertion_passed"] is True
        assert len(d["ast_unified_diff"]) > 0
        assert d["merkle_block_hash"] is not None


def test_ast_syntax_compilation_all_domains():
    """Verify that every domain's patched code is syntactically valid Python AST."""
    for domain, data in ENTERPRISE_PILOT_DOMAINS.items():
        original_ast = ast.parse(data["original_code"])
        assert original_ast is not None, f"Original code failed to parse for {domain}"

        patched_ast = ast.parse(data["patched_code"])
        assert patched_ast is not None, f"Patched code failed to parse for {domain}"


def test_fastapi_endpoints(client):
    """Test FastAPI simulation router endpoints."""
    # GET targets
    res_targets = client.get("/api/simulation/enterprise-drill/targets")
    assert res_targets.status_code == 200
    targets_data = res_targets.json()
    assert "targets" in targets_data
    assert len(targets_data["targets"]) == 4

    # GET metrics
    res_metrics = client.get("/api/simulation/enterprise-drill/metrics")
    assert res_metrics.status_code == 200
    metrics_data = res_metrics.json()
    assert metrics_data["active_enterprise_domains_protected"] == 4
    assert metrics_data["total_enterprise_arr_protected_usd"] == 840000
    assert metrics_data["mean_waf_clamp_latency_ms"] <= 0.20

    # GET history
    res_history = client.get("/api/simulation/enterprise-drill/history")
    assert res_history.status_code == 200
    history_data = res_history.json()
    assert "history" in history_data
    assert len(history_data["history"]) >= 4

    # POST launch drill
    res_launch = client.post(
        "/api/simulation/enterprise-drill/launch",
        json={
            "target_domain": "hyperscale.dev",
            "custom_scenario": "Pytest API Integration Drill",
            "attacker_ip": "198.51.100.222",
        },
    )
    assert res_launch.status_code == 200
    launch_data = res_launch.json()
    assert launch_data["waf_clamp_assertion_passed"] is True
    assert launch_data["mean_waf_clamp_latency_ms"] <= 0.20
    assert launch_data["ast_autofix_assertion_passed"] is True
    assert len(launch_data["domain_results"]) == 1
    assert launch_data["domain_results"][0]["domain"] == "hyperscale.dev"
