"""
Pytest suite for SageAI Autonomous BGP Anycast Disaster Recovery & Multi-Region Failover Orchestrator.
Tests sub-45ms route convergence, 99.999% SLA boundary preservation, and FastAPI routes.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.infrastructure.bgp_failover_orchestrator import (
    BgpFailoverOrchestrator,
    bgp_failover_orchestrator,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_bgp_failover_orchestrator_service():
    """Verify Anycast POP health, failover convergence, and route restoration."""
    service = BgpFailoverOrchestrator()
    status = service.get_failover_status()
    assert status["total_edge_pops"] == 5
    assert status["healthy_active_primaries"] == 4
    assert status["overall_mean_latency_ms"] < status["sla_threshold_ms"]

    # Trigger sub-45ms failover for Ashburn POP
    failover_res = service.trigger_autonomous_failover(
        pop_id="POP-US-EAST",
        reason="Optical transit cable cut in northern Virginia corridor",
    )
    assert failover_res["status"] == "FAILOVER_CONVERGED"
    assert failover_res["convergence_time_ms"] <= 45
    assert failover_res["traffic_drained_to"] == "POP-GLOBAL-HOT-STANDBY"
    assert failover_res["merkle_record_hash"] is not None

    # Verify state updated in POPs
    pops = service.list_anycast_pops()
    ashburn = next(p for p in pops if p["pop_id"] == "POP-US-EAST")
    assert ashburn["bgp_status"] == "ROUTE_WITHDRAWN_FAILED_OVER"
    assert not ashburn["is_active_primary"]

    # Restore route
    restore_res = service.restore_anycast_route("POP-US-EAST")
    assert restore_res["status"] == "ROUTE_RESTORED"
    assert restore_res["bgp_status"] == "ANNOUNCING_PREF_100"

    ashburn_restored = next(p for p in service.list_anycast_pops() if p["pop_id"] == "POP-US-EAST")
    assert ashburn_restored["is_active_primary"] is True

    # Error on unknown POP
    with pytest.raises(ValueError):
        service.trigger_autonomous_failover("POP-UNKNOWN")


def test_bgp_failover_fastapi_endpoints(client):
    """Test FastAPI BGP failover endpoints."""
    # GET /api/infrastructure/bgp-failover/status
    res = client.get("/api/infrastructure/bgp-failover/status")
    assert res.status_code == 200
    data = res.json()
    assert data["total_edge_pops"] == 5
    assert data["sla_threshold_ms"] == 0.20

    # POST /api/infrastructure/bgp-failover/trigger
    trig_res = client.post(
        "/api/infrastructure/bgp-failover/trigger",
        json={"pop_id": "POP-EU-WEST", "reason": "Simulated Frankfurt power degradation"},
    )
    assert trig_res.status_code == 200
    trig_data = trig_res.json()
    assert trig_data["status"] == "FAILOVER_CONVERGED"
    assert trig_data["convergence_time_ms"] <= 45

    # POST /api/infrastructure/bgp-failover/restore
    rest_res = client.post(
        "/api/infrastructure/bgp-failover/restore",
        json={"pop_id": "POP-EU-WEST"},
    )
    assert rest_res.status_code == 200
    rest_data = rest_res.json()
    assert rest_data["status"] == "ROUTE_RESTORED"
