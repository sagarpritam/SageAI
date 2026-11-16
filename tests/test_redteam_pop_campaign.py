"""
Pytest suite for SageAI Autonomous Red Team Simulation Campaign Engine.
Tests adversary attack scenario generation, sub-15ms containment assertions,
Merkle proof logging, aggregate resilience metrics, and FastAPI routes.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.simulation.redteam_pop_campaign import (
    RedTeamPopCampaignService,
    redteam_pop_campaign_service,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_redteam_pop_campaign_service():
    """Verify red team scenarios, execution logic, latency SLA, and metrics."""
    service = RedTeamPopCampaignService()

    # List scenarios
    scenarios = service.list_scenarios()
    assert len(scenarios) == 4
    scenario_ids = [s["scenario_id"] for s in scenarios]
    assert "SCENARIO-STUFFING-01" in scenario_ids
    assert "SCENARIO-HIJACK-02" in scenario_ids
    assert "SCENARIO-EBPF-EVASION-03" in scenario_ids
    assert "SCENARIO-HNDL-04" in scenario_ids

    # Metrics before runs
    metrics = service.get_metrics()
    assert metrics["total_scenarios_configured"] == 4
    assert metrics["containment_sla_ms"] == 15.0
    assert metrics["overall_resilience_score_pct"] > 99.0

    # Launch single targeted scenario
    run = service.launch_scenario("SCENARIO-STUFFING-01")
    assert run["status"] == "CONTAINED_AND_SEVERED"
    assert run["containment_latency_ms"] <= 15.0
    assert run["sla_met"] is True
    assert run["merkle_record_hash"] is not None

    # Launch all scenarios in batch
    batch = service.launch_all_campaigns()
    assert batch["campaign_status"] == "ALL_CAMPAIGNS_SIMULATED_AND_CONTAINED"
    assert batch["total_scenarios_executed"] == 4
    assert batch["zero_day_bypass_count"] == 0
    assert len(batch["results"]) == 4

    # Metrics after runs
    updated_metrics = service.get_metrics()
    assert updated_metrics["completed_drill_runs"] == 5
    assert updated_metrics["mean_containment_latency_ms"] <= 15.0


def test_redteam_pop_campaign_fastapi(client: TestClient):
    """Verify FastAPI routes for red team scenarios, metrics, launch, and launch-all."""
    # GET scenarios
    res = client.get("/api/simulation/redteam-pop/scenarios")
    assert res.status_code == 200
    data = res.json()
    assert data["total"] == 4
    assert len(data["scenarios"]) == 4

    # GET metrics
    met_res = client.get("/api/simulation/redteam-pop/metrics")
    assert met_res.status_code == 200
    met_data = met_res.json()
    assert met_data["containment_sla_ms"] == 15.0
    assert met_data["system_posture"] == "HARDENED_AUTONOMOUS_DEFENSE_ACTIVE"

    # POST launch
    launch_res = client.post(
        "/api/simulation/redteam-pop/launch",
        json={"scenario_id": "SCENARIO-HIJACK-02"},
    )
    assert launch_res.status_code == 200
    launch_data = launch_res.json()
    assert launch_data["status"] == "CONTAINED_AND_SEVERED"
    assert launch_data["containment_latency_ms"] <= 15.0
    assert launch_data["merkle_record_hash"] is not None

    # POST launch-all
    all_res = client.post("/api/simulation/redteam-pop/launch-all", json={})
    assert all_res.status_code == 200
    all_data = all_res.json()
    assert all_data["campaign_status"] == "ALL_CAMPAIGNS_SIMULATED_AND_CONTAINED"
    assert len(all_data["results"]) == 4
