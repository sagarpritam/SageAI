import pytest
from app.services.infrastructure.multicloud_wan_mesh import MulticloudWanMeshService


@pytest.fixture
def temp_wan_service(tmp_path):
    ledger = str(tmp_path / "test_wan_ledger.json")
    return MulticloudWanMeshService(ledger_path=ledger)


def test_wan_telemetry_initialization(temp_wan_service):
    telemetry = temp_wan_service.get_telemetry()
    assert telemetry["inter_cloud_latency_ms"] < telemetry["inter_cloud_sla_ms"]
    assert telemetry["monthly_egress_cost_avoided_usd"] > 40000.0
    assert telemetry["bgp_evpn_peering_health_pct"] == 100.0
    assert telemetry["mesh_status"] == "ZERO_EGRESS_OPTIMIZED"


def test_wan_routes_listing(temp_wan_service):
    routes = temp_wan_service.get_routes()
    assert len(routes) >= 4
    aws_gcp = next(r for r in routes if "AWS-GCP" in r["id"])
    assert "ZERO_EGRESS" in aws_gcp["egress_fee_status"]
    assert aws_gcp["status"] == "ACTIVE_PRIMARY"


def test_wan_optimize_paths(temp_wan_service):
    receipt = temp_wan_service.optimize_paths(
        routing_policy="ZERO_EGRESS_LOWEST_LATENCY",
        rebalance_ratio_pct=30.0,
    )
    assert receipt["mesh_status"] == "BGP_EVPN_PATHS_CONVERGED_ZERO_EGRESS"
    assert "SEAL-WAN-" in receipt["audit_verification_seal"]
    assert receipt["bgp_convergence_latency_ms"] < 5.0
    assert receipt["monthly_projected_savings_usd"] > 45000.0

    # Ensure updated telemetry
    telemetry = temp_wan_service.get_telemetry()
    assert telemetry["monthly_egress_cost_avoided_usd"] > 48250.0
