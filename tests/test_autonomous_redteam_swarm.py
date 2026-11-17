import pytest
from app.services.security.autonomous_redteam_swarm import AutonomousRedteamSwarmService


@pytest.fixture
def temp_redteam_service(tmp_path):
    ledger = str(tmp_path / "test_redteam_ledger.json")
    return AutonomousRedteamSwarmService(ledger_path=ledger)


def test_redteam_metrics_initialization(temp_redteam_service):
    metrics = temp_redteam_service.get_metrics()
    assert metrics["total_attacks_synthesized"] > 50000
    assert metrics["swarm_bypass_resistance_rate"] == "99.96%"
    assert metrics["mean_time_to_mitigate_ms"] < 25.0
    assert metrics["swarm_status"] == "CONTINUOUS_EVOLVING_DRILL_ACTIVE"


def test_redteam_campaigns_listing(temp_redteam_service):
    campaigns = temp_redteam_service.get_campaigns()
    assert len(campaigns) >= 4
    c01 = next(c for c in campaigns if "RED-SWARM-CAMP-01" in c["id"])
    assert c01["severity"] == "CRITICAL"
    assert c01["success_rate_pct"] < 0.1


def test_redteam_launch_drill(temp_redteam_service):
    receipt = temp_redteam_service.launch_drill(
        target_component="LLM-Inference-Engine",
        attack_vector="ZERO_WIDTH_TOKEN_INJECTION",
        intensity_level="HYPERSCALE_SWARM",
    )
    assert receipt["drill_status"] == "SWARM_DRILL_COMPLETED_DEFENSE_LOCKED"
    assert "SEAL-REDTEAM-" in receipt["audit_verification_seal"]
    assert receipt["attacks_generated"] == 1250
    assert receipt["attacks_neutralized"] == 1249
    assert receipt["mitigation_latency_ms"] < 20.0

    # Verify metrics updated
    metrics = temp_redteam_service.get_metrics()
    assert metrics["total_attacks_synthesized"] > 52490
