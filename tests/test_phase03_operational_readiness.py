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
