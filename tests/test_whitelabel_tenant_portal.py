"""
Pytest suite for SageAI Customer-Facing Whitelabel Enterprise Tenant Portal.
Tests CISO dashboard views, SLA metrics, AST patch approval, emergency SOC escalation, and FastAPI routes.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.portal.whitelabel_tenant_portal import (
    whitelabel_tenant_portal,
    WhitelabelTenantPortal,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_tenant_portal_service():
    """Verify tenant portal dashboard and CISO workflows."""
    service = WhitelabelTenantPortal()
    portals = service.list_portals()
    assert len(portals) == 4

    # Get Apex dashboard
    apex = service.get_portal_dashboard("org-apex")
    assert apex["primary_ciso"] == "Marcus Vance"
    assert apex["uptime_pct"] == 100.0
    assert apex["mean_waf_clamp_ms"] <= 0.20
    assert len(apex["pending_ast_patches"]) >= 1

    # Approve AST patch
    patch_id = apex["pending_ast_patches"][0]["patch_id"]
    approval = service.approve_ast_patch("org-apex", patch_id)
    assert approval["status"] == "APPROVED_AND_APPLIED"
    assert approval["approved_by"] == "Marcus Vance"
    assert approval["merkle_record_hash"] is not None

    # Verify removed from pending and added to applied
    updated_apex = service.get_portal_dashboard("org-apex")
    assert not any(p["patch_id"] == patch_id for p in updated_apex["pending_ast_patches"])
    assert any(p["patch_id"] == patch_id for p in updated_apex["applied_ast_patches"])

    # Escalate to SOC
    esc_res = service.escalate_to_soc(
        tenant_id="org-apex",
        incident_type="UNUSUAL_OUTBOUND_EGRESS",
        description="High-frequency egress spike detected on secondary trader subnet.",
    )
    assert esc_res["status"] == "SOC_ENGAGED"
    assert esc_res["tier"] == "TIER_3_TACTICAL_WARROOM"
    assert esc_res["merkle_record_hash"] is not None


def test_tenant_portal_fastapi_endpoints(client):
    """Test FastAPI tenant portal routes."""
    # GET /api/portal/tenant/org-nexus/dashboard
    res = client.get("/api/portal/tenant/org-nexus/dashboard")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "PORTAL_LOADED"
    assert data["dashboard"]["primary_ciso"] == "Dr. Sarah Lin"

    # POST /api/portal/tenant/org-hyperscale/approve-patch
    appr_res = client.post(
        "/api/portal/tenant/org-hyperscale/approve-patch",
        json={"patch_id": "AST-PATCH-HYPER-06"},
    )
    assert appr_res.status_code == 200
    appr_data = appr_res.json()
    assert appr_data["status"] == "PATCH_APPROVED"

    # POST /api/portal/tenant/org-nexus/escalate-soc
    esc_res = client.post(
        "/api/portal/tenant/org-nexus/escalate-soc",
        json={
            "incident_type": "CLINICAL_TRIAL_RECORD_INTEGRITY_ALERT",
            "description": "Unauthorized access probe blocked on Patient Cohort DB.",
        },
    )
    assert esc_res.status_code == 200
    esc_data = esc_res.json()
    assert esc_data["status"] == "SOC_ESCALATED"
    assert esc_data["escalation"]["escalation_id"].startswith("SOC-ESC-")
