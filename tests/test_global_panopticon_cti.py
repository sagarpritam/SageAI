"""
Pytest suite for SageAI Global Threat Intelligence & Dark Web Panopticon Sync.
Tests dark-web surveillance across enterprise domains, predictive eBPF XDP filter synthesis, and FastAPI routes.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.intelligence.global_panopticon_cti import (
    GlobalPanopticonCti,
    global_panopticon_cti,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_panopticon_cti_service():
    """Verify continuous surveillance and predictive eBPF synthesis logic."""
    service = GlobalPanopticonCti()
    summary = service.get_panopticon_summary()
    assert summary["total_monitored_domains"] == 4
    assert summary["total_darkweb_threats_intercepted"] == 4
    assert summary["feed_status"] == "REAL_TIME_STREAMING_ONLINE"

    # Domain filtering
    apex_leaks = service.list_darkweb_leaks(domain="apex-securities.io")
    assert len(apex_leaks) == 1
    assert apex_leaks[0]["threat_actor"] == "APT-FIN8"

    nexus_leaks = service.list_darkweb_leaks(domain="nexusbiohealth.com")
    assert len(nexus_leaks) == 1
    assert nexus_leaks[0]["threat_actor"] == "APT-41"

    # Trigger predictive eBPF synthesis for unshielded Nexus leak
    synth_res = service.trigger_predictive_ebpf_synthesis("LEAK-NEXUS-4412")
    assert synth_res["status"] == "PREEMPTIVELY_SHIELDED"
    assert synth_res["hook_mode"] == "XDP_INGRESS_ZERO_COPY"
    assert synth_res["latency_overhead_ns"] <= 40
    assert synth_res["merkle_record_hash"] is not None

    # Error on unknown leak
    with pytest.raises(ValueError):
        service.trigger_predictive_ebpf_synthesis("NON_EXISTENT_LEAK")


def test_panopticon_cti_fastapi_endpoints(client):
    """Test FastAPI panopticon endpoints."""
    # GET /api/intelligence/panopticon/summary
    sum_res = client.get("/api/intelligence/panopticon/summary")
    assert sum_res.status_code == 200
    sum_data = sum_res.json()
    assert sum_data["total_monitored_domains"] == 4

    # GET /api/intelligence/panopticon/leaks
    leaks_res = client.get("/api/intelligence/panopticon/leaks")
    assert leaks_res.status_code == 200
    leaks = leaks_res.json()
    assert len(leaks) >= 4

    # Filtered leaks
    filtered_res = client.get("/api/intelligence/panopticon/leaks?domain=vanguard-aero.def")
    assert filtered_res.status_code == 200
    vanguard_leaks = filtered_res.json()
    assert len(vanguard_leaks) == 1
    assert vanguard_leaks[0]["threat_actor"] == "APT-28"

    # POST /api/intelligence/panopticon/predictive-ebpf
    synth_res = client.post(
        "/api/intelligence/panopticon/predictive-ebpf",
        json={"leak_id": "LEAK-HYPER-8819"},
    )
    assert synth_res.status_code == 200
    data = synth_res.json()
    assert data["status"] == "PREEMPTIVELY_SHIELDED"
    assert "BPF-PREDICT-" in data["policy_id"]
