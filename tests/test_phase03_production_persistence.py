"""Phase 3 Tests: Production Persistence, Auth/Tenant Contracts, Observability, FinOps & DLQ."""

import json
import os
import subprocess
import sys
import uuid
from unittest.mock import AsyncMock, patch

import pytest
from sqlalchemy import select

import app.core.database as db_module
from app.core.observability import (
    record_llm_cost_metric,
    record_patch_validation_outcome,
    record_scan_observation,
)
from app.core.rate_limit import resolve_rate_limit_storage_uri
from app.core.telemetry import generate_span_id, generate_trace_id
from app.models.operations import (
    CanaryTokenRecord,
    DeadLetterJob,
    DeceptionEventRecord,
    OrgLLMUsage,
    SecurityIncident,
)
from app.models.webhook import Webhook
from app.routers.webhook_routes import fire_webhook
from app.services.ai_resilience import LLMQuotaExceededError, token_tracker
from app.services.llm.gateway import LLMGateway


async def _create_tenant_headers(client, prefix: str, role: str = "admin"):
    uid = uuid.uuid4().hex[:8]
    email = f"{prefix}_{uid}@sageai-phase3.com"
    password = "StrongPassword123!"
    org_name = f"Phase3_{prefix}_{uid}"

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


def test_core_mode_public_route_allowlist_and_warroom_auth():
    """Verify core mode (SAGEAI_ENABLE_LABS=false) has no unexpected unauthenticated routes."""
    probe = r"""
import json
from fastapi.routing import APIRoute
from fastapi.testclient import TestClient
from app.main import app

AUTH_DEPS = {
    "get_current_user",
    "require_role",
    "role_checker",
    "get_optional_user",
    "get_current_active_user",
    "verify_api_key",
}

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

no_auth_paths = []
total_ops = 0
for full_path, r, router_deps in walk_routes(app.routes):
    total_ops += len([m for m in (r.methods or ()) if m not in ("HEAD", "OPTIONS")])
    deps = collect_deps(r.dependant)
    for rdep in router_deps:
        call = getattr(rdep, "dependency", None)
        if call is not None:
            deps.add(getattr(call, "__name__", str(call)))
    has_auth = bool(deps & AUTH_DEPS) or any("role" in d.lower() or "auth" in d.lower() or "user" in d.lower() for d in deps)
    if not has_auth:
        no_auth_paths.append(full_path)

c = TestClient(app)
warroom_get = c.get("/warroom/events").status_code
warroom_post = c.post("/warroom/events", json={"type": "telemetry"}).status_code
dlq_get = c.get("/ops/dlq").status_code
finops_get = c.get("/metrics/finops").status_code
print(json.dumps({
    "total_ops": total_ops,
    "no_auth_paths": sorted(set(no_auth_paths)),
    "warroom_get": warroom_get,
    "warroom_post": warroom_post,
    "dlq_get": dlq_get,
    "finops_get": finops_get,
}))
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

    allowed_public = {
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
    unexpected = set(data["no_auth_paths"]) - allowed_public
    assert unexpected == set(), f"Unexpected unauthenticated core routes: {unexpected}"
    assert "/warroom/events" not in data["no_auth_paths"]
    assert data["warroom_get"] in (401, 403)
    assert data["warroom_post"] in (401, 403)
    assert data["dlq_get"] in (401, 403)
    assert data["finops_get"] in (401, 403)


@pytest.mark.asyncio
async def test_incident_and_deception_persistence_and_idor_blocking(client):
    """Incidents and deception entities persist to DB and reject cross-tenant access."""
    headers_a, _ = await _create_tenant_headers(client, "tenant_a")
    headers_b, _ = await _create_tenant_headers(client, "tenant_b")

    # 1. Tenant A creates incident
    inc_res = await client.post(
        "/incidents/ingest",
        headers=headers_a,
        json={
            "title": "SSRF Metadata Probe on Tenant A",
            "severity": "CRITICAL",
            "source": "WAF",
            "details": {"ip": "203.0.113.55"},
        },
    )
    assert inc_res.status_code == 201
    inc_id = inc_res.json()["incident"]["incident_id"]

    # DB row verified in SecurityIncident
    async with db_module.AsyncSessionLocal() as db:
        row = await db.get(SecurityIncident, inc_id)
        assert row is not None
        assert row.title == "SSRF Metadata Probe on Tenant A"

    # Tenant B MUST be blocked from reading, mutating, or remediating Tenant A's incident
    assert (
        await client.get(f"/incidents/{inc_id}", headers=headers_a)
    ).status_code == 200
    assert (
        await client.get(f"/incidents/{inc_id}", headers=headers_b)
    ).status_code == 404
    assert (
        await client.post(
            f"/incidents/{inc_id}/action",
            headers=headers_b,
            json={"action": "BLOCK_IP_FIREWALL"},
        )
    ).status_code == 404
    assert (
        await client.post(f"/incidents/{inc_id}/remediate", headers=headers_b)
    ).status_code == 404

    # 2. Tenant A creates canary + probe
    canary_res = await client.post(
        "/deception/canary",
        headers=headers_a,
        json={"token_type": "aws_key", "label": "Tenant A Prod Canary"},
    )
    assert canary_res.status_code == 200
    token_id = canary_res.json()["canary_token"]["token_id"]

    probe_res = await client.post(
        "/deception/probe",
        headers=headers_a,
        json={"path": "/.env", "source_ip": "198.51.100.77", "user_agent": "sqlmap"},
    )
    assert probe_res.status_code == 200
    event_id = probe_res.json()["event"]["event_id"]

    async with db_module.AsyncSessionLocal() as db:
        assert await db.get(CanaryTokenRecord, token_id) is not None
        assert await db.get(DeceptionEventRecord, event_id) is not None

    # Tenant B sees none of Tenant A's deception artifacts
    tokens_b = (await client.get("/deception/tokens", headers=headers_b)).json()[
        "tokens"
    ]
    alerts_b = (await client.get("/deception/alerts", headers=headers_b)).json()[
        "alerts"
    ]
    assert all(t["token_id"] != token_id for t in tokens_b)
    assert all(a["event_id"] != event_id for a in alerts_b)


def test_rate_limit_storage_uri_resolution():
    """Verify distributed Redis rate-limit storage selection with memory fallback."""
    with patch.dict(
        os.environ, {"RATE_LIMIT_STORAGE_URI": "redis://custom-redis:6379/9"}
    ):
        assert resolve_rate_limit_storage_uri() == "redis://custom-redis:6379/9"

    with patch.dict(os.environ, {"RATE_LIMIT_STORAGE_URI": ""}, clear=False):
        with patch("socket.create_connection", side_effect=OSError("offline")):
            assert resolve_rate_limit_storage_uri() == "memory://"

        class _DummySock:
            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

        with patch("socket.create_connection", return_value=_DummySock()):
            uri = resolve_rate_limit_storage_uri()
            assert uri.startswith(("redis://", "rediss://"))


@pytest.mark.asyncio
async def test_prometheus_phase3_metrics_and_otlp_export(client):
    """Verify scan_duration_seconds, patch_validation_pass_rate, llm_tokens_cost_usd_total, and OTLP spans."""
    headers, _ = await _create_tenant_headers(client, "obs")

    record_scan_observation("completed", "sync", 1.25)
    record_patch_validation_outcome(True)
    record_llm_cost_metric("openai", "gpt-4o-mini", 1500, 0.0012)

    metrics_res = await client.get("/metrics")
    assert metrics_res.status_code == 200
    body = metrics_res.text
    assert "scan_duration_seconds_bucket" in body
    assert "patch_validation_pass_rate" in body
    assert "llm_tokens_cost_usd_total" in body

    trace_id = generate_trace_id()
    span_id = generate_span_id()
    await client.get("/health", headers={"traceparent": f"00-{trace_id}-{span_id}-01"})

    otel_res = await client.get("/telemetry/otel", headers=headers)
    assert otel_res.status_code == 200
    otel_data = otel_res.json()
    assert "resourceSpans" in otel_data
    spans = otel_data["resourceSpans"][0]["scopeSpans"][0]["spans"]
    assert any(s["traceId"] == trace_id for s in spans)


@pytest.mark.asyncio
async def test_finops_llm_quota_enforcement_and_endpoint(client):
    """Verify durable per-org LLM spend quota blocks excess calls and reports on /metrics/finops."""
    headers, _ = await _create_tenant_headers(client, "finops")
    fin_res = await client.get("/metrics/finops", headers=headers)
    assert fin_res.status_code == 200
    fin_data = fin_res.json()
    org_id = fin_data["organization_id"]
    assert fin_data["llm_quota"]["quota_exceeded"] is False

    # Record usage exceeding default monthly budget
    async with db_module.AsyncSessionLocal() as db:
        row = OrgLLMUsage(
            organization_id=org_id,
            prompt_tokens=5_000_000,
            completion_tokens=2_000_000,
            request_count=10,
            total_cost_usd=9999.0,
            monthly_budget_usd=25.0,
        )
        await db.merge(row)
        await db.commit()
        assert await token_tracker.async_check_budget(db, org_id) is False

    gw = LLMGateway()
    with pytest.raises(LLMQuotaExceededError):
        await gw.generate("Test prompt", org_id=org_id)

    after_res = await client.get("/metrics/finops", headers=headers)
    assert after_res.status_code == 200
    assert after_res.json()["llm_quota"]["quota_exceeded"] is True


@pytest.mark.asyncio
async def test_dlq_webhook_failure_capture_replay_and_worker_health(client):
    """Verify failed webhooks enter Dead-Letter Queue, respect tenant isolation, replay cleanly, and report on /health/worker."""
    headers_a, _ = await _create_tenant_headers(client, "dlq_a")
    headers_b, _ = await _create_tenant_headers(client, "dlq_b")
    org_a = (await client.get("/metrics/finops", headers=headers_a)).json()[
        "organization_id"
    ]

    # Register active webhook for Org A and fail delivery
    async with db_module.AsyncSessionLocal() as db:
        hook = Webhook(
            url="https://example.com/hook-phase3",
            event="scan.completed",
            organization_id=org_a,
            secret="test-secret-key",
            is_active=True,
        )
        db.add(hook)
        await db.commit()

        with patch(
            "app.routers.webhook_routes.deliver_single_webhook",
            new=AsyncMock(return_value=(False, "503 down")),
        ):
            await fire_webhook("scan.completed", org_a, {"scan_id": "s1"}, db)

        dlq_rows = (
            (
                await db.execute(
                    select(DeadLetterJob).where(DeadLetterJob.organization_id == org_a)
                )
            )
            .scalars()
            .all()
        )
        assert len(dlq_rows) >= 1
        job_id = dlq_rows[0].id

    # Tenant B cannot list or replay Tenant A's DLQ job
    list_b = await client.get("/ops/dlq", headers=headers_b)
    assert list_b.status_code == 200
    assert all(j["id"] != job_id for j in list_b.json()["jobs"])
    assert (
        await client.post(f"/ops/dlq/{job_id}/replay", headers=headers_b)
    ).status_code == 404

    # Tenant A sees job and replays successfully
    list_a = await client.get("/ops/dlq", headers=headers_a)
    assert any(
        j["id"] == job_id and j["status"] == "pending" for j in list_a.json()["jobs"]
    )

    with patch(
        "app.routers.webhook_routes.deliver_single_webhook",
        new=AsyncMock(return_value=(True, "")),
    ):
        replay_res = await client.post(f"/ops/dlq/{job_id}/replay", headers=headers_a)
    assert replay_res.status_code == 200
    assert replay_res.json()["job"]["status"] == "replayed"

    # Worker readiness probe responds cleanly
    health_w = await client.get("/health/worker")
    assert health_w.status_code == 200
    hw_data = health_w.json()
    assert "broker_connected" in hw_data
    assert "dlq_pending_count" in hw_data
