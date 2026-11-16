"""
Pytest suite for SageAI Automated SOC Incident Response Playbooks,
Dynamic eBPF Packet-Filter Tuning, and CISO Emergency Kill-Switch Workflows.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.soc.soc_playbook_engine import (
    DEFAULT_PLAYBOOKS,
    SocPlaybookEngine,
    soc_playbook_engine,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_list_soc_playbooks():
    """Verify all 4 automated playbooks are registered with valid steps."""
    engine = SocPlaybookEngine()
    playbooks = engine.list_playbooks()
    assert len(playbooks) >= 4
    pb_ids = {p["playbook_id"] for p in playbooks}
    expected = {
        "PB-RANSOMWARE-CONTAINMENT",
        "PB-APT-C2-TERMINATION",
        "PB-CLOUD-IMDS-LOCKDOWN",
        "PB-SUPPLY-CHAIN-QUARANTINE",
    }
    assert expected.issubset(pb_ids)

    for pb in playbooks:
        assert pb["automated"] is True
        assert len(pb["steps"]) >= 4
        assert pb["severity"] in {"CRITICAL", "HIGH"}


@pytest.mark.asyncio
async def test_execute_soc_playbook():
    """Test automated execution of ransomware containment playbook."""
    engine = SocPlaybookEngine()
    result = await engine.execute_playbook(
        playbook_id="PB-RANSOMWARE-CONTAINMENT",
        target_environment="production-fintech-grid",
        operator_role="ciso",
    )

    assert result["status"] == "COMPLETED_CONTAINED"
    assert result["containment_ratio"] == 1.0
    assert result["human_downtime_seconds"] == 0.0
    assert result["elapsed_ms"] > 0.0
    assert len(result["steps_executed"]) == 4
    assert result["merkle_record_hash"] is not None
    assert len(result["merkle_record_hash"]) == 64


def test_get_and_tune_ebpf_filter():
    """Test dynamic live eBPF XDP packet-filter tuning."""
    engine = SocPlaybookEngine()
    current = engine.get_ebpf_tuning()
    assert current["xdp_mode"] == "NATIVE_DRIVER"
    assert current["drop_action"] == "XDP_DROP"

    updated = engine.tune_ebpf_filter(
        xdp_mode="OFFLOAD_NIC",
        drop_action="XDP_DROP",
        ring_buffer_size_mb=128,
        blocked_cidrs=["198.51.100.0/24", "10.0.99.0/24"],
        blocked_ports=[4444, 1337, 9000],
        tuned_by="secops_lead",
    )

    assert updated["xdp_mode"] == "OFFLOAD_NIC"
    assert updated["ring_buffer_size_mb"] == 128
    assert "10.0.99.0/24" in updated["blocked_cidrs"]
    assert 9000 in updated["blocked_ports"]
    assert updated["active_rules_count"] == 5


def test_ebpf_tuning_validation_errors():
    """Ensure invalid parameters are rejected with ValueError."""
    engine = SocPlaybookEngine()
    with pytest.raises(ValueError, match="Invalid xdp_mode"):
        engine.tune_ebpf_filter(xdp_mode="INVALID_MODE")

    with pytest.raises(ValueError, match="ring_buffer_size_mb must be between"):
        engine.tune_ebpf_filter(ring_buffer_size_mb=1024)


def test_ciso_killswitch_lifecycle():
    """Test emergency operational kill-switch engage, authorization, and disarm."""
    engine = SocPlaybookEngine()
    switches = engine.get_killswitches_status()
    assert len(switches) == 4
    ks_ids = {s["id"] for s in switches}
    assert "KS-INGRESS-SEVER" in ks_ids

    # Unauthorized role must be blocked
    with pytest.raises(PermissionError, match="Unauthorized"):
        engine.trigger_killswitch(
            killswitch_id="KS-INGRESS-SEVER",
            action="ENGAGE",
            operator_name="Anonymous Guest",
            operator_role="untrusted_analyst",
            reason="Unverified attempt",
        )

    # Authorized CISO engagement
    engaged = engine.trigger_killswitch(
        killswitch_id="KS-INGRESS-SEVER",
        action="ENGAGE",
        operator_name="Marcus Vance",
        operator_role="ciso",
        reason="Active APT breach attempt detected on perimeter ingress",
    )
    assert engaged["status"] == "ENGAGED_ACTIVE"
    assert "CERT-KS-" in engaged["certificate_id"]
    assert len(engaged["certificate_sha256"]) == 64

    # Disarm
    disarmed = engine.trigger_killswitch(
        killswitch_id="KS-INGRESS-SEVER",
        action="DISARM",
        operator_name="Marcus Vance",
        operator_role="ciso",
        reason="Threat neutralized by AST AutoFix",
    )
    assert disarmed["status"] == "ARMED_STANDBY"


def test_fastapi_endpoints_integration(client):
    """Test full FastAPI contract for SOC Playbooks and eBPF routes."""
    # GET list
    res_list = client.get("/api/soc/playbooks/list")
    assert res_list.status_code == 200
    assert len(res_list.json()["playbooks"]) >= 4

    # POST execute
    res_exec = client.post(
        "/api/soc/playbooks/execute",
        json={
            "playbook_id": "PB-APT-C2-TERMINATION",
            "target_environment": "staging-dual-cloud",
            "operator_role": "ciso",
        },
    )
    assert res_exec.status_code == 200
    exec_data = res_exec.json()
    assert exec_data["status"] == "COMPLETED_CONTAINED"
    assert exec_data["containment_ratio"] == 1.0

    # GET tuning
    res_tuning = client.get("/api/soc/playbooks/ebpf/tuning")
    assert res_tuning.status_code == 200
    assert "xdp_mode" in res_tuning.json()

    # POST tune
    res_tune = client.post(
        "/api/soc/playbooks/ebpf/tune",
        json={
            "xdp_mode": "NATIVE_DRIVER",
            "ring_buffer_size_mb": 64,
            "blocked_cidrs": ["198.51.100.0/24"],
        },
    )
    assert res_tune.status_code == 200
    assert res_tune.json()["xdp_mode"] == "NATIVE_DRIVER"

    # GET killswitch status
    res_ks = client.get("/api/soc/playbooks/killswitch/status")
    assert res_ks.status_code == 200
    assert len(res_ks.json()["killswitches"]) == 4

    # POST trigger killswitch
    res_trigger = client.post(
        "/api/soc/playbooks/killswitch/trigger",
        json={
            "killswitch_id": "KS-EGRESS-QUARANTINE",
            "action": "ENGAGE",
            "operator_name": "Marcus Vance",
            "operator_role": "ciso",
            "reason": "Test emergency containment activation",
        },
    )
    assert res_trigger.status_code == 200
    trigger_data = res_trigger.json()
    assert trigger_data["status"] == "ENGAGED_ACTIVE"
    assert "certificate_id" in trigger_data
