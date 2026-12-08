"""Phase 5 Enterprise Trust Tests: Ground-Truth Benchmarks, Sandbox Execution, SOC2, SCIM & IaC."""

import json
import os
import uuid
from pathlib import Path
from unittest.mock import patch

import pytest
import yaml  # type: ignore[import-untyped]
from sqlalchemy import select

import app.core.database as db_module
from app.models.benchmarks import BenchmarkRunRecord, SCIMIdentity
from app.models.remediation_patch import RemediationPatch
from app.services.sagepatch.sandbox_runner import _sanitized_sandbox_env


async def _create_tenant_headers(client, prefix: str):
    uid = uuid.uuid4().hex[:8]
    email = f"{prefix}_{uid}@sageai-phase5.com"
    password = "StrongPassword123!"
    org_name = f"Phase5_{prefix}_{uid}"
    reg = await client.post(
        "/auth/register",
        json={"email": email, "password": password, "organization_name": org_name},
    )
    assert reg.status_code == 201
    login = await client.post(
        "/auth/login", json={"email": email, "password": password}
    )
    assert login.status_code == 200
    token = login.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}, org_name


@pytest.mark.asyncio
async def test_public_benchmark_harness_and_persistence(client):
    """Verify OWASP Benchmark, Juice Shop & SWE-bench-Security suites execute and persist."""
    res = await client.get("/benchmarks/public")
    assert res.status_code == 200
    data = res.json()
    assert data["summary"]["f1_score"] >= 0.95
    assert data["summary"]["patch_compile_pass_rate"] == 1.0
    suite_names = {s["suite_name"] for s in data["suites"]}
    assert suite_names == {"owasp_benchmark", "owasp_juice_shop", "swe_bench_security"}

    async with db_module.AsyncSessionLocal() as db:
        rows = (await db.execute(select(BenchmarkRunRecord))).scalars().all()
        assert len(rows) >= 3

    # /benchmarks/run requires admin auth
    assert (await client.post("/benchmarks/run")).status_code in (401, 403)
    headers, _ = await _create_tenant_headers(client, "bench")
    run_res = await client.post("/benchmarks/run", headers=headers)
    assert run_res.status_code == 200
    assert run_res.json()["summary"]["precision"] == 1.0


@pytest.mark.asyncio
async def test_sagepatch_ephemeral_test_sandbox_enforcement(client):
    """Verify SagePatch executes unit tests in an isolated secret-stripped sandbox."""
    with patch.dict(
        os.environ, {"SECRET_KEY": "super-secret", "DATABASE_URL": "postgres://x"}
    ):
        sandbox_env = _sanitized_sandbox_env(Path("."))
    assert "SECRET_KEY" not in sandbox_env
    assert "DATABASE_URL" not in sandbox_env

    headers, _ = await _create_tenant_headers(client, "sandbox")

    # 1. Passing unit test produces Tested & Green proposal
    ok_res = await client.post(
        "/autofix/propose",
        headers=headers,
        json={
            "repository": "acme/calc",
            "file_path": "calculator.py",
            "vulnerability_type": "Unsafe eval",
            "severity": "HIGH",
            "original_code": "def add_expr(s):\n    return eval(s)\n",
            "patched_code": "import ast\ndef add_expr(s):\n    return ast.literal_eval(s)\n",
            "test_code": "from calculator import add_expr\ndef test_ok():\n    assert add_expr('[1, 2]') == [1, 2]\n",
        },
    )
    assert ok_res.status_code == 201
    patch_id = ok_res.json()["patch_id"]

    async with db_module.AsyncSessionLocal() as db:
        row = await db.get(RemediationPatch, patch_id)
        assert row is not None
        details = json.loads(row.sandbox_details)
        assert details["tested_and_green"] is True
        assert details["sandbox_execution"]["tests_executed"] is True
        assert details["sandbox_execution"]["tests_passed"] is True
        assert details["sandbox_execution"]["network_isolated"] is True

    # 2. Failing unit test MUST be rejected (422) before creating PR candidate
    bad_res = await client.post(
        "/autofix/propose",
        headers=headers,
        json={
            "repository": "acme/calc",
            "file_path": "calculator.py",
            "vulnerability_type": "Unsafe eval",
            "severity": "HIGH",
            "original_code": "def add_expr(s):\n    return eval(s)\n",
            "patched_code": "import ast\ndef add_expr(s):\n    return ast.literal_eval(s)\n",
            "test_code": "from calculator import add_expr\ndef test_fail():\n    assert add_expr('[1, 2]') == [999]\n",
        },
    )
    assert bad_res.status_code == 422
    assert "sandbox" in bad_res.json()["detail"].lower()


@pytest.mark.asyncio
async def test_soc2_type1_control_evidence_and_hash_chain(client):
    """Verify SOC 2 Type I control evidence computes real AuditLog hash chains and enforces auth."""
    assert (await client.get("/compliance/soc2/evidence")).status_code in (401, 403)
    headers, _ = await _create_tenant_headers(client, "soc2")

    res = await client.get("/compliance/soc2/evidence", headers=headers)
    assert res.status_code == 200
    data = res.json()
    assert data["framework"] == "SOC 2 Type I"
    assert len(data["audit_chain_head"]) == 64
    control_ids = {c["control_id"] for c in data["controls"]}
    assert control_ids == {"CC6.1", "CC6.6", "CC7.2", "CC8.1"}


@pytest.mark.asyncio
async def test_scim_v2_directory_sync_and_tenant_isolation(client):
    """Verify SCIM v2.0 provisioning, filtering, patching, cross-tenant blocking, and deprovisioning."""
    assert (await client.get("/scim/v2/Users")).status_code in (401, 403)

    headers_a, _ = await _create_tenant_headers(client, "scim_a")
    headers_b, _ = await _create_tenant_headers(client, "scim_b")

    scim_email = f"okta_{uuid.uuid4().hex[:8]}@corp-sso.com"
    create_res = await client.post(
        "/scim/v2/Users",
        headers=headers_a,
        json={
            "externalId": "okta-u-1001",
            "userName": scim_email,
            "displayName": "Alice SecOps",
            "active": True,
            "role": "member",
        },
    )
    assert create_res.status_code == 201
    created = create_res.json()
    uid = created["id"]
    assert created["userName"] == scim_email
    assert created["active"] is True

    # Filter lookup via SCIM v2 filter param
    list_res = await client.get(
        "/scim/v2/Users",
        headers=headers_a,
        params={"filter": f'userName eq "{scim_email}"'},
    )
    assert list_res.status_code == 200
    assert list_res.json()["totalResults"] == 1
    assert list_res.json()["Resources"][0]["id"] == uid

    # Org B cannot read, patch, or delete Org A's SCIM user
    assert (
        await client.get(f"/scim/v2/Users/{uid}", headers=headers_b)
    ).status_code == 404
    assert (
        await client.patch(
            f"/scim/v2/Users/{uid}", headers=headers_b, json={"active": False}
        )
    ).status_code == 404
    assert (
        await client.delete(f"/scim/v2/Users/{uid}", headers=headers_b)
    ).status_code == 404

    # Org A deactivates via SCIM PatchOp then deletes user
    patch_res = await client.patch(
        f"/scim/v2/Users/{uid}",
        headers=headers_a,
        json={"Operations": [{"op": "replace", "path": "active", "value": False}]},
    )
    assert patch_res.status_code == 200
    assert patch_res.json()["active"] is False

    del_res = await client.delete(f"/scim/v2/Users/{uid}", headers=headers_a)
    assert del_res.status_code == 204

    async with db_module.AsyncSessionLocal() as db:
        ident = (
            await db.execute(select(SCIMIdentity).where(SCIMIdentity.user_id == uid))
        ).scalar_one_or_none()
        assert ident is None


def test_helm_terraform_and_nightly_workflow_artifacts_present_and_valid():
    """Verify Zero-Trust Helm, Terraform, and nightly benchmark workflow files parse cleanly."""
    chart = yaml.safe_load(Path("helm/sageai/Chart.yaml").read_text(encoding="utf-8"))
    values = yaml.safe_load(Path("helm/sageai/values.yaml").read_text(encoding="utf-8"))
    nightly = yaml.safe_load(
        Path(".github/workflows/nightly-benchmarks.yml").read_text(encoding="utf-8")
    )
    netpol = Path("helm/sageai/templates/networkpolicy.yaml").read_text(
        encoding="utf-8"
    )
    tf_main = Path("terraform/modules/sageai_enclave/main.tf").read_text(
        encoding="utf-8"
    )

    assert chart["name"] == "sageai"
    assert values["env"]["SAGEAI_ENABLE_LABS"] == "false"
    assert values["networkPolicy"]["enabled"] is True
    assert "NetworkPolicy" in netpol
    assert "aws_kms_key" in tf_main and "storage_encrypted" in tf_main
    assert "benchmark-evals" in nightly["jobs"]
