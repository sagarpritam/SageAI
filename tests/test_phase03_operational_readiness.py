"""Phase 3 tests: structured scan/job metrics, alert evaluation, and backup/rollback gate."""

import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

import pytest

from app.core.observability import (
    get_scan_telemetry_snapshot,
    record_llm_cost_metric,
    record_osint_coverage,
    record_scan_observation,
    record_scan_queue_delay,
    record_scan_retry,
)
from app.models.operations import DeadLetterJob
from app.services.worker.fleet_manager import fleet_manager
from scripts.verify_backup_and_migrations import main as verify_backup_main

ROOT = Path(__file__).resolve().parent.parent


def test_structured_telemetry_snapshot_records_queue_delay_osint_and_retries():
    created_at = datetime.now(timezone.utc) - timedelta(seconds=1.5)
    delay_ms = record_scan_queue_delay(created_at)
    assert delay_ms >= 1000.0

    record_scan_observation("completed", "worker", 2.5)
    retries_after = record_scan_retry("worker")
    assert retries_after >= 1

    cov = record_osint_coverage(11, 13)
    assert cov == pytest.approx(11 / 13, abs=1e-4)

    record_llm_cost_metric("openai", "gpt-4o-mini", 1000, 0.0025)

    snap = get_scan_telemetry_snapshot()
    assert snap["queue_delay_ms"]["p95"] >= 1000.0
    assert snap["duration_ms"]["p95"] >= 2000.0
    assert snap["osint_source_coverage"]["latest_ratio"] == cov
    assert snap["osint_source_coverage"]["sample_count"] >= 1
    assert snap["runtime_retries"] >= retries_after
    assert snap["observed_llm_cost_usd"] >= 0.0025


@pytest.mark.asyncio
async def test_operations_metrics_alerts_and_worker_health_truth(
    client, auth_headers, db_session
):
    dlq_job = DeadLetterJob(
        id=str(uuid.uuid4()),
        queue_name="scan_worker",
        job_type="run_scan",
        organization_id="ops-alert-org",
        payload_json='{"scan_id":"s-1"}',
        error_message="Simulated transient worker crash",
        attempts=2,
        status="pending",
    )
    db_session.add(dlq_job)
    await db_session.commit()

    res = await client.get("/metrics/operations", headers=auth_headers)
    assert res.status_code == 200, res.text
    data = res.json()

    fleet = data["scan_fleet"]
    for key in (
        "backlog_depth",
        "running_scans",
        "completed_scans",
        "failed_scans",
        "cancelled_scans",
        "error_rate",
        "total_retries",
        "queue_delay_ms",
        "duration_ms",
        "osint_source_coverage",
        "cost_per_scan_usd",
        "execution_mode",
        "dlq_pending_count",
    ):
        assert key in fleet, f"Missing scan_fleet metric: {key}"

    assert data["overall_status"] in ("warning", "critical")
    alert_ids = {a["id"] for a in data["alerts"]["active"]}
    assert "dlq_pending_alert" in alert_ids

    # Worker fleet probe must report degraded when production has offline broker
    with (
        patch("app.services.worker.fleet_manager.settings.ENV", "production"),
        patch("app.services.worker.fleet_manager.is_broker_online", return_value=False),
    ):
        prod_status = await fleet_manager.get_fleet_status(db_session)
    assert prod_status["status"] == "degraded"
    assert prod_status["execution_mode"] == "local_async_fallback"


def test_backup_restore_and_migration_rollback_gate():
    rc = verify_backup_main(["--run-migration-drill"])
    assert rc == 0

    ci_yml = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    assert "scripts/verify_backup_and_migrations.py --run-migration-drill" in ci_yml


@pytest.mark.asyncio
async def test_readiness_probes_fail_closed_with_503(client):
    """DB and worker readiness probes return 503 when unhealthy or degraded."""
    with patch(
        "app.core.database.check_db_connectivity",
        return_value={
            "database": "unreachable",
            "status": "unhealthy",
            "latency_ms": 2.1,
            "pool": {},
            "error": "connection refused",
        },
    ):
        for probe_path in ("/health/ready", "/health/db"):
            resp = await client.get(probe_path)
            assert resp.status_code == 503
            assert resp.json()["database"] == "unreachable"

    with patch(
        "app.services.worker.fleet_manager.fleet_manager.get_fleet_status",
        return_value={
            "status": "degraded",
            "execution_mode": "local_async_fallback",
            "broker_connected": False,
            "active_workers": 0,
            "scans": {},
        },
    ):
        w_info = await client.get("/health/worker")
        assert w_info.status_code == 200
        assert w_info.json()["status"] == "degraded"

        w_strict = await client.get("/health/worker?strict=true")
        assert w_strict.status_code == 503
        assert w_strict.json()["status"] == "degraded"


def test_slos_report_insufficient_data_without_samples_and_evaluate_breaches():
    """SLO evaluator does not fabricate green states when zero samples exist."""
    from app.services.monitoring.metrics_service import evaluate_slos

    cold = evaluate_slos(
        queue_delay_ms={"p50": 0.0, "p95": 0.0, "avg": 0.0, "sample_count": 0},
        finished_scans=0,
        error_rate=0.0,
        alert_p95_ms=0.0,
        alert_sample_count=0,
        hours_since_sync=1.0,
        pending_dlq=0,
        broker_connected=False,
        is_production=False,
    )
    by_id = {o["id"]: o for o in cold["objectives"]}
    assert by_id["scan_queue_delay_p95_ms"]["status"] == "insufficient_data"
    assert by_id["scan_completion_rate"]["status"] == "insufficient_data"
    assert by_id["alert_dispatch_p95_ms"]["status"] == "insufficient_data"
    assert by_id["production_broker_availability"]["status"] == "not_applicable"
    assert cold["summary"]["overall_slo_compliant"] is True

    breached = evaluate_slos(
        queue_delay_ms={"p50": 120.0, "p95": 450.0, "avg": 200.0, "sample_count": 4},
        finished_scans=10,
        error_rate=0.30,
        alert_p95_ms=250.0,
        alert_sample_count=3,
        hours_since_sync=2.0,
        pending_dlq=2,
        broker_connected=False,
        is_production=True,
    )
    b_by_id = {o["id"]: o for o in breached["objectives"]}
    assert b_by_id["scan_queue_delay_p95_ms"]["status"] == "met"
    assert b_by_id["scan_completion_rate"]["status"] == "breached"
    assert b_by_id["alert_dispatch_p95_ms"]["status"] == "met"
    assert b_by_id["worker_dlq_pending"]["status"] == "breached"
    assert b_by_id["production_broker_availability"]["status"] == "breached"
    assert breached["summary"]["overall_slo_compliant"] is False
    assert breached["summary"]["breached"] == 3


@pytest.mark.asyncio
async def test_alert_dispatcher_records_real_latency_timing():
    """Successful alert webhook dispatch appends a real latency timing sample."""
    import httpx as _httpx

    from app.models.notification import NotificationChannel
    from app.services.alerting.dispatcher import send_to_channel
    from app.services.monitoring.metrics_service import _ALERT_LATENCY_SAMPLES

    before = len(_ALERT_LATENCY_SAMPLES)
    channel = NotificationChannel(
        id="ch-slo-test",
        organization_id="org-slo",
        name="Ops Slack",
        channel_type="slack",
        webhook_url="https://hooks.slack.com/services/T00/B00/XXX",
        min_severity="high",
        is_active=True,
    )
    mock_resp = _httpx.Response(status_code=200, text="ok")
    with (
        patch(
            "app.services.alerting.dispatcher.is_safe_webhook_url",
            return_value=(True, ""),
        ),
        patch("httpx.AsyncClient.post", return_value=mock_resp),
    ):
        ok = await send_to_channel(
            channel=channel,
            title="Test Alert",
            target="https://example.com",
            severity="high",
            risk_score=75.0,
            details="Test details",
        )
    assert ok is True
    assert len(_ALERT_LATENCY_SAMPLES) == before + 1


def test_deploy_workflow_and_prod_compose_parity():
    """Deploy workflow and production Compose enforce safe defaults and worker smoke check."""
    deploy_yml = (ROOT / ".github" / "workflows" / "deploy.yml").read_text(
        encoding="utf-8"
    )
    assert "SAGEAI_ENABLE_SAGESTRIKE=false" in deploy_yml
    assert "ENCRYPTION_KEY=" in deploy_yml
    assert "--check-worker" in deploy_yml

    prod_compose = (ROOT / "docker-compose.prod.yml").read_text(encoding="utf-8")
    assert "SAGEAI_ENABLE_SAGESTRIKE" in prod_compose
    assert "ENCRYPTION_KEY" in prod_compose
