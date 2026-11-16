"""
Pytest suite for SageAI Dark Web Sinkhole Campaign & Adversary De-Masking Engine.
Tests honeypot deployment, canary token disbursement, adversary de-masking, and FastAPI endpoints.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.intelligence.darkweb_sinkhole_engine import (
    DarkWebSinkholeEngine,
    darkweb_sinkhole_engine,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_darkweb_sinkhole_service():
    """Verify honeypot campaigns, canary bait deployment, and adversary de-masking logic."""
    service = DarkWebSinkholeEngine()
    summary = service.get_sinkhole_summary()
    assert summary["total_active_campaigns"] == 4
    assert summary["total_adversary_probes_intercepted"] >= 19
    assert summary["de_masked_apt_actors"] == 4
    assert summary["sinkhole_gateway_status"] == "HIGH_CONFIDENCE_HONEYNET_ONLINE"

    # Domain filtering
    apex_campaigns = service.list_campaigns(domain="apex-securities.io")
    assert len(apex_campaigns) == 1
    assert apex_campaigns[0]["targeted_actor"] == "APT-FIN8"

    # Deploy new canary bait
    bait_res = service.deploy_bait(
        domain="apex-securities.io",
        bait_type="CANARY_API_KEY_STASH",
        underground_channel="BreachForums / Russian Market Telegram",
    )
    assert bait_res["status"] == "BAIT_DEPLOYED"
    assert bait_res["canary_token_id"].startswith("CANARY-")
    assert bait_res["merkle_record_hash"] is not None

    # Trigger intercept on existing campaign
    intercept_res = service.trigger_intercept(
        campaign_id="SINK-APEX-01",
        simulated_ip="194.26.29.114",
    )
    assert intercept_res["status"] == "ADVERSARY_DE_MASKED"
    assert intercept_res["threat_actor"] == "APT-FIN8"
    assert intercept_res["adversary_ip"] == "194.26.29.114"
    assert intercept_res["attribution_confidence_pct"] >= 99.0
    assert "BPF-XDP-DROP-" in intercept_res["ebpf_policy_applied"]
    assert intercept_res["merkle_record_hash"] is not None

    # Error handling on unknown campaign
    with pytest.raises(ValueError):
        service.trigger_intercept("NON_EXISTENT_CAMPAIGN")

    # List de-masked actors
    actors = service.list_demasked_actors()
    assert len(actors) == 4
    actor_ids = [a["actor_id"] for a in actors]
    assert "APT-FIN8" in actor_ids
    assert "APT-41" in actor_ids
    assert "Lazarus Group" in actor_ids
    assert "APT-28" in actor_ids


def test_darkweb_sinkhole_fastapi_endpoints(client):
    """Test FastAPI dark web sinkhole endpoints."""
    # GET /api/intelligence/sinkhole/summary
    sum_res = client.get("/api/intelligence/sinkhole/summary")
    assert sum_res.status_code == 200
    sum_data = sum_res.json()
    assert sum_data["total_active_campaigns"] >= 4

    # GET /api/intelligence/sinkhole/campaigns
    camp_res = client.get("/api/intelligence/sinkhole/campaigns")
    assert camp_res.status_code == 200
    campaigns = camp_res.json()
    assert len(campaigns) >= 4

    # Filtered by domain
    filt_res = client.get("/api/intelligence/sinkhole/campaigns?domain=hyperscale.dev")
    assert filt_res.status_code == 200
    hyper_camps = filt_res.json()
    assert len(hyper_camps) == 1
    assert hyper_camps[0]["targeted_actor"] == "Lazarus Group"

    # POST /api/intelligence/sinkhole/deploy-bait
    deploy_res = client.post(
        "/api/intelligence/sinkhole/deploy-bait",
        json={
            "domain": "nexusbiohealth.com",
            "bait_type": "SYNTHETIC_FASTQ_BEACON",
            "underground_channel": "Dread Onion Network",
        },
    )
    assert deploy_res.status_code == 200
    deploy_data = deploy_res.json()
    assert deploy_data["status"] == "BAIT_DEPLOYED"

    # POST /api/intelligence/sinkhole/trigger-intercept
    inter_res = client.post(
        "/api/intelligence/sinkhole/trigger-intercept",
        json={
            "campaign_id": "SINK-VANGUARD-04",
            "simulated_ip": "91.240.118.201",
        },
    )
    assert inter_res.status_code == 200
    inter_data = inter_res.json()
    assert inter_data["status"] == "ADVERSARY_DE_MASKED"
    assert inter_data["threat_actor"] == "APT-28"

    # GET /api/intelligence/sinkhole/actors
    act_res = client.get("/api/intelligence/sinkhole/actors")
    assert act_res.status_code == 200
    actors = act_res.json()
    assert len(actors) == 4
