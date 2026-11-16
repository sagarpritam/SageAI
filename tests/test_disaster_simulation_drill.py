"""
Pytest suite for SageAI Autonomous Multi-Region Disaster Simulation Drill Engine.
Tests chaos injection, Frankfurt + GovCloud simultaneous flapping, sub-45ms convergence,
zero packet loss failover drain, route recovery, and FastAPI endpoints.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.infrastructure.disaster_simulation_drill import (
    DisasterSimulationDrillService,
    disaster_simulation_drill,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_disaster_simulation_drill_service():
    """Verify disaster simulation drill logic, convergence SLA, and recovery."""
    service = DisasterSimulationDrillService()

    # Initial status check
    status = service.get_drill_status()
    assert status["drill_active"] is False
    assert status["sla_boundary"]["max_acceptable_convergence_ms"] == 45.0
    assert status["sla_boundary"]["hot_standby_node"] == "POP-GLOBAL-HOT-STANDBY"
    assert status["system_status"] == "ALL_REGIONAL_POPS_NOMINAL"

    # Launch chaos drill
    drill = service.launch_chaos_drill(
        scenario="Multi-Region Flap Test",
        saturated_load_gbps=2.4,
        packet_rate_pps=450000,
        affected_pops=["POP-EU-WEST", "POP-GOV-WEST"],
    )
    assert drill["status"] == "FAILOVER_CONVERGED"
    assert drill["convergence_time_ms"] <= 45.0
    assert drill["sla_met"] is True
    assert drill["packet_loss_pct"] == 0.00
    assert drill["hot_standby_target"] == "POP-GLOBAL-HOT-STANDBY"
    assert len(drill["route_swing_details"]) == 2
    assert drill["merkle_record_hash"] is not None

    # Status during active drill
    active_status = service.get_drill_status()
    assert active_status["drill_active"] is True
    assert active_status["system_status"] == "CHAOS_DRILL_IN_PROGRESS"

    # Recover chaos drill
    rec = service.recover_chaos_drill(drill_id=drill["drill_id"])
    assert rec["status"] == "ALL_PRIMARY_ROUTES_RECOVERED"
    assert "POP-EU-WEST" in rec["recovered_pops"]
    assert "POP-GOV-WEST" in rec["recovered_pops"]
    assert rec["bgp_announcement"] == "ANNOUNCING_PREF_100_RESTORED"

    # Status after recovery
    final_status = service.get_drill_status()
    assert final_status["drill_active"] is False
    assert final_status["system_status"] == "ALL_REGIONAL_POPS_NOMINAL"


def test_disaster_simulation_drill_fastapi(client: TestClient):
    """Verify FastAPI routes for disaster drill status, launch, and recover."""
    # GET status
    res = client.get("/api/infrastructure/disaster-drill/status")
    assert res.status_code == 200
    data = res.json()
    assert "sla_boundary" in data
    assert data["sla_boundary"]["max_acceptable_convergence_ms"] == 45.0

    # POST launch
    launch_res = client.post(
        "/api/infrastructure/disaster-drill/launch",
        json={
            "scenario": "Simultaneous Frankfurt + GovCloud Flap Chaos Drill",
            "saturated_load_gbps": 2.4,
            "packet_rate_pps": 450000,
            "affected_pops": ["POP-EU-WEST", "POP-GOV-WEST"],
        },
    )
    assert launch_res.status_code == 200
    launch_data = launch_res.json()
    assert launch_data["status"] == "FAILOVER_CONVERGED"
    assert launch_data["convergence_time_ms"] <= 45.0
    assert launch_data["packet_loss_pct"] == 0.00
    assert launch_data["merkle_record_hash"] is not None

    # POST recover
    recover_res = client.post(
        "/api/infrastructure/disaster-drill/recover",
        json={"drill_id": launch_data["drill_id"]},
    )
    assert recover_res.status_code == 200
    recover_data = recover_res.json()
    assert recover_data["status"] == "ALL_PRIMARY_ROUTES_RECOVERED"
    assert recover_data["bgp_announcement"] == "ANNOUNCING_PREF_100_RESTORED"
