"""Contract tests for product scope classification, safe defaults, and claims inventory."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from app.core.config import Settings
from app.core.product_scope import ROUTE_PREFIX_CATALOG, SUPPORTED_CORE_WORKFLOW

ROOT = Path(__file__).resolve().parent.parent

EXPECTED_PUBLIC_PATHS = {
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


def test_settings_field_defaults_disable_experimental_and_labs():
    """Experimental research, Frontier Labs, and SageStrike must default to False in config."""
    assert Settings.model_fields["SAGEAI_ENABLE_EXPERIMENTAL"].default is False
    assert Settings.model_fields["SAGEAI_ENABLE_LABS"].default is False
    assert Settings.model_fields["SAGEAI_ENABLE_SAGESTRIKE"].default is False

    dashboard_tsx = (
        ROOT / "sage-web" / "src" / "app" / "dashboard" / "page.tsx"
    ).read_text(encoding="utf-8")
    assert 'process.env.NEXT_PUBLIC_ENABLE_LABS === "true"' in dashboard_tsx
    assert 'process.env.NEXT_PUBLIC_ENABLE_LABS !== "false"' not in dashboard_tsx


def test_clean_default_disables_experimental_and_labs_and_enforces_auth():
    """With no env flags, app boots in core-supported mode, 404s experimental routes, and enforces auth."""
    probe = f"""
import json, re
from fastapi.routing import APIRoute
from fastapi.testclient import TestClient
from app.core.config import settings
from app.core.product_scope import build_scope_summary
from app.main import app

PUBLIC_ALLOWLIST = {sorted(EXPECTED_PUBLIC_PATHS)!r}

summary = build_scope_summary(
    app,
    experimental_enabled=settings.experimental_routes_enabled,
    labs_enabled=settings.labs_enabled,
)

def walk_routes(routes, prefix=""):
    for r in routes:
        if isinstance(r, APIRoute):
            yield prefix + r.path, r
        elif hasattr(r, "original_router"):
            ctx = getattr(r, "include_context", None)
            ctx_prefix = getattr(ctx, "prefix", "") or ""
            yield from walk_routes(r.original_router.routes, prefix + ctx_prefix)
        elif hasattr(r, "routes"):
            yield from walk_routes(r.routes, prefix)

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

deprecated_paths = []
no_auth_paths = []
non_401 = []

client = TestClient(app, raise_server_exceptions=False)
for full_path, r in walk_routes(app.routes):
    if r.deprecated:
        deprecated_paths.append(full_path)
    deps = collect_deps(r.dependant)
    has_auth = any(
        k in d.lower() for d in deps for k in ("current_user", "get_current", "role", "auth", "api_key")
    )
    for method in sorted(r.methods or ()):
        if method in ("HEAD", "OPTIONS"):
            continue
        if not has_auth:
            no_auth_paths.append(full_path)
        if full_path not in set(PUBLIC_ALLOWLIST):
            url = re.sub(r"\\{{[^}}]+\\}}", "test-id", full_path)
            res = client.request(method, url)
            if res.status_code not in (401, 403):
                non_401.append((res.status_code, method, full_path))

disabled_checks = {{
    path: client.request(method, path).status_code
    for method, path in (
        ("GET", "/zkp/proof"),
        ("POST", "/web3-security/audit"),
        ("GET", "/darkweb-radar/scan"),
        ("GET", "/industrial-scada/plcs"),
        ("GET", "/micro-hotpatch/patches"),
        ("GET", "/kyber-mesh-vpn/peers"),
        ("GET", "/telecom-5g/slices"),
        ("GET", "/api/fukaya-ainf/objects"),
    )
}}

health = client.get("/health").json()
print(json.dumps({{
    "exp": settings.experimental_routes_enabled,
    "labs": settings.labs_enabled,
    "summary": summary,
    "health": health,
    "deprecated_paths": sorted(set(deprecated_paths)),
    "no_auth_paths": sorted(set(no_auth_paths)),
    "non_401": non_401,
    "disabled_checks": disabled_checks,
}}))
"""
    env = os.environ.copy()
    env.pop("SAGEAI_ENABLE_EXPERIMENTAL", None)
    env.pop("SAGEAI_ENABLE_LABS", None)
    proc = subprocess.run(
        [sys.executable, "-c", probe],
        capture_output=True,
        text=True,
        env=env,
        check=True,
    )
    data = json.loads(proc.stdout.strip().splitlines()[-1])

    assert data["exp"] is False
    assert data["labs"] is False
    assert data["summary"]["product_scope_mode"] == "core-supported"
    assert data["summary"]["mounted_operations"]["experimental"] == 0
    assert data["summary"]["unclassified_paths"] == []

    health = data["health"]
    assert health["product_scope_mode"] == "core-supported"
    assert health["experimental_routes_enabled"] is False
    assert health["labs_enabled"] is False
    assert "mounted_operations" in health
    for legacy_key in (
        "scanners",
        "intelligence_modules",
        "endpoints",
        "new_in_v2",
        "new_in_v3",
    ):
        assert legacy_key not in health

    for path, status_code in data["disabled_checks"].items():
        assert status_code == 404, f"Expected {path} disabled (404), got {status_code}"

    assert "/export" in data["deprecated_paths"]
    assert any(
        p.startswith("/intel/") or p == "/intel" for p in data["deprecated_paths"]
    )

    unexpected_public = set(data["no_auth_paths"]) - EXPECTED_PUBLIC_PATHS
    assert unexpected_public == set(), (
        f"Unexpected public core routes: {unexpected_public}"
    )
    assert data["non_401"] == [], f"Protected default routes leaked: {data['non_401']}"


def test_extended_and_full_modes_classify_every_registered_route():
    """All routes across extended-experimental and full-frontier-labs modes must be classified."""
    probe = """
import json
from app.core.config import settings
from app.core.product_scope import build_scope_summary
from app.main import app

print(json.dumps(build_scope_summary(
    app,
    experimental_enabled=settings.experimental_routes_enabled,
    labs_enabled=settings.labs_enabled,
)))
"""
    mode_results = []
    for exp_flag, labs_flag, expected_mode in (
        ("true", "false", "extended-experimental"),
        ("true", "true", "full-frontier-labs"),
    ):
        env = os.environ.copy()
        env["SAGEAI_ENABLE_EXPERIMENTAL"] = exp_flag
        env["SAGEAI_ENABLE_LABS"] = labs_flag
        proc = subprocess.run(
            [sys.executable, "-c", probe],
            capture_output=True,
            text=True,
            env=env,
            check=True,
        )
        summary = json.loads(proc.stdout.strip().splitlines()[-1])
        assert summary["product_scope_mode"] == expected_mode
        assert summary["unclassified_paths"] == []
        assert summary["mounted_operations"]["experimental"] > 0
        mode_results.append(summary)

    # Core supported operation count must stay identical across all gating flags.
    assert (
        mode_results[0]["mounted_operations"]["supported"]
        == mode_results[1]["mounted_operations"]["supported"]
    )


def test_docs_and_catalog_cover_supported_workflow():
    """Every workflow stage points to existing files and classified prefixes."""
    docs_path = ROOT / "docs" / "PRODUCT_SCOPE_AND_CLAIMS.md"
    assert docs_path.exists()
    content = docs_path.read_text(encoding="utf-8")
    assert "Claims Register" in content

    for feature in SUPPORTED_CORE_WORKFLOW:
        assert len(feature.implementation) > 0
        assert len(feature.test_coverage) > 0
        for prefix in feature.prefixes:
            key = prefix.lstrip("/")
            assert key in ROUTE_PREFIX_CATALOG
            assert ROUTE_PREFIX_CATALOG[key].tier.value == "supported"
        for impl_path in feature.implementation:
            assert (ROOT / impl_path).exists(), f"Missing impl file: {impl_path}"
        for test_path in feature.test_coverage:
            assert (ROOT / test_path).exists(), f"Missing test file: {test_path}"


@pytest.mark.asyncio
async def test_product_scope_endpoint_auth_and_payload(client, auth_headers):
    unauth = await client.get("/product-scope")
    assert unauth.status_code == 401

    res = await client.get("/product-scope", headers=auth_headers)
    assert res.status_code == 200, res.text
    payload = res.json()
    assert payload["unclassified_paths"] == []
    assert payload["mounted_operations"]["supported"] > 0
    assert len(payload["supported_features"]) == len(SUPPORTED_CORE_WORKFLOW)
    assert len(payload["route_catalog"]) >= len(ROUTE_PREFIX_CATALOG)
