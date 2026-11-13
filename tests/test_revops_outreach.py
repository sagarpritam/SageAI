"""
Unit and API Integration Tests for Enterprise RevOps & CISO Cold Outreach Engine.
"""

from fastapi.testclient import TestClient

from app.main import app
from app.services.outreach_service import get_outreach_service

client = TestClient(app)


def test_revops_campaigns_endpoint():
    res = client.get("/api/revops/campaigns")
    assert res.status_code == 200
    campaigns = res.json()["campaigns"]
    assert len(campaigns) >= 4
    assert any(c["campaign_id"] == "CAMP-FINTECH-Q4" for c in campaigns)
    assert any(c["campaign_id"] == "CAMP-DEFENSE-DOB" for c in campaigns)


def test_revops_leads_endpoint():
    res = client.get("/api/revops/leads")
    assert res.status_code == 200
    leads = res.json()["leads"]
    assert len(leads) >= 4

    # Check that Vanguard Aerospace Defense is present
    aero = next((l for l in leads if l["lead_id"] == "LEAD-AERO-04"), None)
    assert aero is not None
    assert aero["domain"] == "vanguard-aero.def"
    assert aero["easm_pre_recon"]["score"] == 88

    # Filtered by campaign
    res_filtered = client.get("/api/revops/leads?campaign_id=CAMP-FINTECH-Q4")
    assert res_filtered.status_code == 200
    filtered_leads = res_filtered.json()["leads"]
    assert all(l["campaign_id"] == "CAMP-FINTECH-Q4" for l in filtered_leads)


def test_revops_generate_invite_and_dispatch():
    # 1. Generate Invite
    res = client.post("/api/revops/generate-invite", json={"lead_id": "LEAD-APEX-01"})
    assert res.status_code == 200
    data = res.json()
    assert data["lead_id"] == "LEAD-APEX-01"
    assert "token" in data
    assert "dns_challenge_txt" in data
    assert "/onboarding?" in data["wizard_url"]
    assert data["easm_pre_recon"]["score"] == 78

    # 2. Dispatch
    dispatch = client.post("/api/revops/dispatch", json={"lead_id": "LEAD-APEX-01"})
    assert dispatch.status_code == 200
    d_data = dispatch.json()
    assert d_data["status"] == "TRANSMITTED_SUCCESSFULLY"
    assert "DISP-" in d_data["dispatch_id"]


def test_revops_drip_touch_endpoint():
    # Touch 1: Dispatch
    t1 = client.post("/api/revops/drip-touch", json={"lead_id": "LEAD-AERO-04", "touch_number": 1})
    assert t1.status_code == 200
    t1_data = t1.json()
    assert t1_data["new_status"] == "DISPATCHED"
    assert "wizard_link" in t1_data

    # Touch 2: Challenge Verification & Virtual Patch
    t2 = client.post("/api/revops/drip-touch", json={"lead_id": "LEAD-AERO-04", "touch_number": 2})
    assert t2.status_code == 200
    t2_data = t2.json()
    assert t2_data["new_status"] == "CHALLENGE_VERIFIED"
    assert t2_data["dns_verified"] is True
    assert t2_data["waf_clamp_latency_ms"] < 0.20

    # Touch 3: SLA Pilot Activation
    t3 = client.post("/api/revops/drip-touch", json={"lead_id": "LEAD-AERO-04", "touch_number": 3})
    assert t3.status_code == 200
    t3_data = t3.json()
    assert t3_data["new_status"] == "PILOT_ACTIVE"
    assert "SLA-" in t3_data["sla_certificate"]
    assert t3_data["arr_contract_value_usd"] == 220000


def test_revops_run_drip_endpoint():
    res = client.post("/api/revops/run-drip")
    assert res.status_code == 200
    data = res.json()
    assert data["campaign_run_status"] == "COMPLETED_SUCCESSFULLY"
    assert data["total_leads_processed"] >= 4
    assert "$840,000 ARR" in data["total_pipeline_arr_usd"]
    assert data["pipeline_conversion_pct"] == 100.0


def test_revops_metrics_endpoint():
    res = client.get("/api/revops/metrics")
    assert res.status_code == 200
    metrics = res.json()
    assert metrics["total_campaigns"] >= 4
    assert metrics["total_target_leads"] >= 4
    assert metrics["open_rate_pct"] > 50.0
    assert "$840,000 ARR" in metrics["pipeline_contract_value_usd"]
    assert metrics["status"] == "REVOPS_PIPELINE_HEALTHY"


def test_revops_404_error_handling():
    res = client.post("/api/revops/generate-invite", json={"lead_id": "NON_EXISTENT_LEAD"})
    assert res.status_code == 404

    res2 = client.post("/api/revops/dispatch", json={"lead_id": "NON_EXISTENT_LEAD"})
    assert res2.status_code == 404

    res3 = client.post("/api/revops/drip-touch", json={"lead_id": "NON_EXISTENT_LEAD", "touch_number": 1})
    assert res3.status_code == 400

    res4 = client.post("/api/revops/drip-touch", json={"lead_id": "LEAD-APEX-01", "touch_number": 99})
    assert res4.status_code == 422  # pydantic ge/le validation failure


def test_outreach_service_singleton():
    assert get_outreach_service() is get_outreach_service()
