"""Automated FastAPI route-security and multi-tenant isolation contract tests."""

import json
import os
import subprocess
import sys
import uuid
from unittest.mock import patch

import pytest

PUBLIC_CORE_ALLOWLIST = {
    "/",
    "/health",
    "/health/db",
    "/health/ready",
    "/health/worker",
    "/metrics",
    "/auth/register",
    "/auth/login",
    "/auth/refresh",
    "/auth/forgot-password",
    "/auth/reset-password",
    "/auth/sso/config",
    "/auth/sso/saml/metadata",
    "/auth/sso/saml/login",
    "/auth/sso/saml/acs",
    "/auth/sso/oidc/callback",
    "/scan/public/{share_token}",
    "/billing/webhook",
    "/payments/webhook",
    "/org/plans",
    "/org/invites/accept",
    "/reports/languages",
    "/explain/{finding_type}",
    "/gdpr/retention",
    "/badge/scan/{share_token}",
    "/badge/scan/{share_token}.svg",
    "/badge/repo/{owner}/{repo}",
    "/badge/repo/{owner}/{repo}.svg",
    "/benchmarks/public",
}


def test_core_mode_route_auth_and_live_401_enforcement():
    """Verify all non-public core routes (SAGEAI_ENABLE_LABS=false) enforce auth and 401/403."""
    probe = f"""
import json, re
from fastapi.routing import APIRoute
from fastapi.testclient import TestClient
from app.main import app

PUBLIC_ALLOWLIST = {sorted(PUBLIC_CORE_ALLOWLIST)!r}

def walk_routes(routes, prefix="", router_deps=()):
    for r in routes:
        if isinstance(r, APIRoute):
            yield prefix + r.path, r, router_deps
        elif hasattr(r, "original_router"):
            ctx = getattr(r, "include_context", None)
            ctx_prefix = getattr(ctx, "prefix", "") or ""
            ctx_deps = tuple(getattr(ctx, "dependencies", ()) or ())
            yield from walk_routes(
                r.original_router.routes, prefix + ctx_prefix, router_deps + ctx_deps
            )
        elif hasattr(r, "routes"):
            yield from walk_routes(r.routes, prefix, router_deps)

def collect_deps(dep, out=None):
    if out is None:
        out = set()
    if dep is None:
        return out
    call = getattr(dep, "call", None)
    if call is not None:
        out.add(getattr(call, "__name__", str(call)))
    for sub in getattr(dep, "dependencies", []) or []:
        collect_deps(sub, out)
    return out

seen = set()
duplicates = []
no_auth_paths = []
protected_ops = []

for full_path, r, router_deps in walk_routes(app.routes):
    deps = collect_deps(r.dependant)
    for rdep in router_deps:
        call = getattr(rdep, "dependency", None)
        if call is not None:
            deps.add(getattr(call, "__name__", str(call)))
    has_auth = any(
        k in d.lower() for d in deps for k in ("current_user", "get_current", "role", "auth", "api_key")
    )
    for method in sorted(r.methods or ()):
        if method in ("HEAD", "OPTIONS"):
            continue
        key = (method, full_path)
        if key in seen:
            duplicates.append(key)
        seen.add(key)
        if not has_auth:
            no_auth_paths.append(full_path)
        if full_path not in set(PUBLIC_ALLOWLIST):
            protected_ops.append((method, full_path))

client = TestClient(app, raise_server_exceptions=False)
non_401 = []
for method, full_path in protected_ops:
    url = re.sub(r"\\{{[^}}]+\\}}", "test-id", full_path)
    res = client.request(method, url)
    if res.status_code not in (401, 403):
        non_401.append((res.status_code, method, full_path))

print(json.dumps({{
    "total_ops": len(seen),
    "protected_ops": len(protected_ops),
    "duplicates": duplicates,
    "no_auth_paths": sorted(set(no_auth_paths)),
    "non_401": non_401,
}}))
"""
    env = os.environ.copy()
    env["SAGEAI_ENABLE_LABS"] = "false"
    proc = subprocess.run(
        [sys.executable, "-c", probe],
        capture_output=True,
        text=True,
        env=env,
        check=True,
    )
    data = json.loads(proc.stdout.strip().splitlines()[-1])

    assert data["duplicates"] == [], f"Duplicate core routes: {data['duplicates']}"
    assert data["protected_ops"] >= 380
    unexpected_public = set(data["no_auth_paths"]) - PUBLIC_CORE_ALLOWLIST
    assert unexpected_public == set(), (
        f"Unexpected unauthenticated core routes: {unexpected_public}"
    )
    assert data["non_401"] == [], (
        f"Protected core routes failed to return 401/403 unauthenticated: {data['non_401']}"
    )


async def _register_org(client, prefix: str) -> dict[str, str]:
    uid = uuid.uuid4().hex[:8]
    email = f"{prefix}_{uid}@sageai-contract.com"
    password = "StrongPassword123!"
    reg = await client.post(
        "/auth/register",
        json={
            "email": email,
            "password": password,
            "organization_name": f"ContractOrg_{prefix}_{uid}",
        },
    )
    assert reg.status_code == 201
    login = await client.post(
        "/auth/login", json={"email": email, "password": password}
    )
    assert login.status_code == 200
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


@pytest.mark.asyncio
async def test_cross_tenant_resource_isolation(client):
    """Verify Tenant B cannot read, modify, or delete Tenant A's API keys, SCIM users, or webhooks."""
    headers_a = await _register_org(client, "tenant_a")
    headers_b = await _register_org(client, "tenant_b")

    # 1. API Keys isolation
    key_res = await client.post("/api-keys?name=tenant-a-key", headers=headers_a)
    assert key_res.status_code == 200
    key_id = key_res.json()["id"]

    list_b = await client.get("/api-keys", headers=headers_b)
    assert list_b.status_code == 200
    assert all(k["id"] != key_id for k in list_b.json())

    del_b = await client.delete(f"/api-keys/{key_id}", headers=headers_b)
    assert del_b.status_code == 404

    # 2. SCIM v2.0 Users isolation
    scim_res = await client.post(
        "/scim/v2/Users",
        headers=headers_a,
        json={"userName": f"scim_{uuid.uuid4().hex[:8]}@tenant-a.com"},
    )
    assert scim_res.status_code in (200, 201)
    scim_id = scim_res.json()["id"]

    scim_get_b = await client.get(f"/scim/v2/Users/{scim_id}", headers=headers_b)
    assert scim_get_b.status_code == 404

    scim_patch_b = await client.patch(
        f"/scim/v2/Users/{scim_id}", headers=headers_b, json={"active": False}
    )
    assert scim_patch_b.status_code == 404

    # 3. Webhooks isolation
    with patch(
        "app.routers.webhook_routes.is_safe_webhook_url", return_value=(True, "")
    ):
        hook_res = await client.post(
            "/webhooks",
            headers=headers_a,
            params={"url": "https://example.com/hook", "event": "scan.completed"},
        )
    assert hook_res.status_code == 200
    hook_id = hook_res.json()["id"]

    hooks_b = await client.get("/webhooks", headers=headers_b)
    assert hooks_b.status_code == 200
    assert all(h["id"] != hook_id for h in hooks_b.json())

    del_hook_b = await client.delete(f"/webhooks/{hook_id}", headers=headers_b)
    assert del_hook_b.status_code == 404
