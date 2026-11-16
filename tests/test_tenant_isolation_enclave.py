"""
Pytest suite for SageAI Enterprise Multi-Tenant Tenant Isolation & Cryptographic RBAC Enclave.
Tests tenant listing, KMS key rotation, RBAC permission verification, and FastAPI routes.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.security.tenant_isolation_enclave import (
    tenant_isolation_enclave,
    TenantIsolationEnclave,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_tenant_isolation_service():
    """Verify tenant isolation and KMS key rotation."""
    service = TenantIsolationEnclave()
    tenants = service.list_tenants()
    assert len(tenants) == 4

    # Verify Apex tenant
    apex = service.get_tenant("org-apex")
    assert apex is not None
    assert apex["company_name"] == "Apex Global Securities"
    assert "FIPS_203" in apex["isolation_tier"]

    # Test KMS key rotation
    prev_version = apex["kms_key"]["current_key_version"]
    rot_res = service.rotate_kms_key("org-apex")
    assert rot_res["status"] == "KEY_ROTATED_SUCCESSFULLY"
    assert rot_res["new_version"] == prev_version + 1
    assert rot_res["merkle_record_hash"] is not None

    # Test RBAC verification
    auth_res = service.verify_tenant_access("org-apex", "SECURITY_OFFICER", "ebpf:deploy")
    assert auth_res["authorized"] is True
    assert auth_res["enclave_token"].startswith("ENC-TKN-")

    # Test unauthorized RBAC
    unauth_res = service.verify_tenant_access("org-apex", "AUDITOR_READONLY", "soar:execute")
    assert unauth_res["authorized"] is False


def test_tenant_isolation_fastapi_endpoints(client):
    """Test FastAPI tenant isolation endpoints."""
    # GET /api/security/tenants
    res = client.get("/api/security/tenants")
    assert res.status_code == 200
    data = res.json()
    assert data["total_tenants"] == 4
    tenant_ids = [t["tenant_id"] for t in data["tenants"]]
    assert "org-apex" in tenant_ids
    assert "org-nexus" in tenant_ids
    assert "org-hyperscale" in tenant_ids
    assert "org-vanguard" in tenant_ids

    # POST /api/security/tenants/org-apex/rotate-keys
    rot_res = client.post("/api/security/tenants/org-apex/rotate-keys")
    assert rot_res.status_code == 200
    rot_data = rot_res.json()
    assert rot_data["status"] == "KEY_ROTATED"
    assert rot_data["details"]["tenant_id"] == "org-apex"

    # POST /api/security/tenants/org-apex/verify-token
    v_res = client.post(
        "/api/security/tenants/org-apex/verify-token",
        json={"role": "TENANT_ADMIN", "required_permission": "keys:rotate"},
    )
    assert v_res.status_code == 200
    v_data = v_res.json()
    assert v_data["status"] == "VERIFIED"
    assert v_data["enclave_decision"]["authorized"] is True
