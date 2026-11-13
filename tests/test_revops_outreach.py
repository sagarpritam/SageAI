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
    assert len(campaigns) >= 3
    assert any(c["campaign_id"] == "CAMP-FINTECH-Q4" for c in campaigns)


def test_revops_leads_endpoint():
    res = client.get("/api/revops/leads")
    assert res.status_code == 200
    leads = res.json()["leads"]
    assert len(leads) >= 3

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


def test_revops_metrics_endpoint():
    res = client.get("/api/revops/metrics")
    assert res.status_code == 200
    metrics = res.json()
    assert metrics["total_campaigns"] >= 3
    assert metrics["open_rate_pct"] > 50.0
    assert metrics["status"] == "REVOPS_PIPELINE_HEALTHY"


def test_revops_404_error_handling():
    res = client.post("/api/revops/generate-invite", json={"lead_id": "NON_EXISTENT_LEAD"})
    assert res.status_code == 404

    res2 = client.post("/api/revops/dispatch", json={"lead_id": "NON_EXISTENT_LEAD"})
    assert res2.status_code == 404


def test_outreach_service_singleton():
    assert get_outreach_service() is get_outreach_service()

