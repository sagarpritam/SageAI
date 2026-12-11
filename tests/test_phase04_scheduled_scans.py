"""Phase 4 tests: safe scheduled passive scans, Celery Beat dispatch, scope & SSRF enforcement."""

import uuid
from datetime import datetime, timedelta, timezone
from unittest.mock import AsyncMock, patch

import pytest
from sqlalchemy import select

from app.models.asset import Asset
from app.models.audit_log import AuditLog
from app.models.organization import Organization
from app.models.scan import Scan
from app.models.schedule import ScanSchedule
from app.services.schedule_service import dispatch_due_schedules
from app.tasks import celery_app


async def _register_org_admin(client, suffix: str):
    email = f"sched_{suffix}_{uuid.uuid4().hex[:8]}@example.com"
    org_name = f"SchedOrg-{suffix}-{uuid.uuid4().hex[:6]}"
    reg = await client.post(
        "/auth/register",
        json={
            "email": email,
            "password": "StrongPassword!123",
            "organization_name": org_name,
        },
    )
    assert reg.status_code in (200, 201), reg.text
    login = await client.post(
        "/auth/login",
        json={"email": email, "password": "StrongPassword!123"},
    )
    assert login.status_code == 200, login.text
    token = login.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}, org_name


@pytest.mark.asyncio
async def test_create_schedule_blocks_ssrf_and_enforces_passive_defaults(
    client, db_session
):
    headers, _ = await _register_org_admin(client, "ssrf")

    for bad_target in (
        "http://127.0.0.1:8000",
        "http://169.254.169.254/latest/meta-data/",
        "http://localhost:8000",
        "ftp://example.com",
    ):
        resp = await client.post(
            "/schedules",
            headers=headers,
            json={"target": bad_target, "frequency": "weekly"},
        )
        assert resp.status_code == 400, f"{bad_target} should fail SSRF check"

    bad_freq = await client.post(
        "/schedules",
        headers=headers,
        json={"target": "example.com", "frequency": "hourly"},
    )
    assert bad_freq.status_code == 400

    with patch(
        "app.services.schedule_service.validate_public_url", return_value=(True, "")
    ):
        created = await client.post(
            "/schedules",
            headers=headers,
            json={"target": "example.com", "frequency": "daily"},
        )
    assert created.status_code == 201, created.text
    data = created.json()
    assert data["target"] == "https://example.com"
    assert data["frequency"] == "daily"
    assert data["is_active"] is True
    assert data["scan_mode"] == "passive_only"
    assert data["allow_active_probes"] is False
    assert data["next_run_at"] is not None

    audit_row = (
        await db_session.execute(
            select(AuditLog).where(
                AuditLog.action == "SCHEDULE_CREATED",
                AuditLog.resource_id == data["id"],
            )
        )
    ).scalar_one_or_none()
    assert audit_row is not None


@pytest.mark.asyncio
async def test_schedule_org_verified_policy_pause_resume_trigger_and_isolation(
    client, db_session
):
    headers_a, org_a_name = await _register_org_admin(client, "tenant_a")
    headers_b, _ = await _register_org_admin(client, "tenant_b")

    org_a = (
        await db_session.execute(
            select(Organization).where(Organization.name == org_a_name)
        )
    ).scalar_one()
    org_a.require_verified_domains = True
    await db_session.commit()

    with patch(
        "app.services.schedule_service.validate_public_url", return_value=(True, "")
    ):
        denied = await client.post(
            "/schedules",
            headers=headers_a,
            json={"target": "https://verified.example.com", "frequency": "weekly"},
        )
        assert denied.status_code == 403

        db_session.add(
            Asset(
                id=str(uuid.uuid4()),
                organization_id=org_a.id,
                asset_type="domain",
                value="verified.example.com",
                is_verified=True,
            )
        )
        await db_session.commit()

        created = await client.post(
            "/schedules",
            headers=headers_a,
            json={"target": "https://verified.example.com", "frequency": "weekly"},
        )
        assert created.status_code == 201, created.text
        sched_id = created.json()["id"]

        # Tenant B cannot read, mutate, trigger, or delete Tenant A's schedule
        assert (
            await client.patch(
                f"/schedules/{sched_id}",
                headers=headers_b,
                json={"is_active": False},
            )
        ).status_code == 404
        assert (
            await client.post(f"/schedules/{sched_id}/trigger", headers=headers_b)
        ).status_code == 404
        assert (
            await client.delete(f"/schedules/{sched_id}", headers=headers_b)
        ).status_code == 404

        # Pause & resume
        paused = await client.patch(
            f"/schedules/{sched_id}",
            headers=headers_a,
            json={"is_active": False},
        )
        assert paused.status_code == 200
        assert paused.json()["is_active"] is False

        resumed = await client.patch(
            f"/schedules/{sched_id}",
            headers=headers_a,
            json={"is_active": True, "frequency": "monthly"},
        )
        assert resumed.status_code == 200
        assert resumed.json()["is_active"] is True
        assert resumed.json()["frequency"] == "monthly"

        # Manual trigger always runs as passive-only scan and increments counters
        with patch(
            "app.services.schedule_service.fleet_manager.dispatch_scan",
            new=AsyncMock(return_value={"execution_mode": "celery"}),
        ) as mock_dispatch:
            trig = await client.post(
                f"/schedules/{sched_id}/trigger", headers=headers_a
            )
        assert trig.status_code == 200, trig.text
        trig_data = trig.json()
        assert trig_data["status"] == "dispatched"
        assert trig_data["allow_active_probes"] is False
        assert trig_data["schedule"]["run_count"] == 1
        assert trig_data["schedule"]["last_run_at"] is not None
        assert mock_dispatch.await_args.kwargs["allow_active_probes"] is False
        assert mock_dispatch.await_args.kwargs["scan_type"] == "scheduled_passive"


@pytest.mark.asyncio
async def test_dispatch_due_schedules_beat_cycle_and_quota_and_ssrf_guard(
    client, db_session
):
    headers, org_name = await _register_org_admin(client, "beat")
    org = (
        await db_session.execute(
            select(Organization).where(Organization.name == org_name)
        )
    ).scalar_one()

    now = datetime(2026, 12, 11, 12, 0, tzinfo=timezone.utc)
    due_sched = ScanSchedule(
        id=str(uuid.uuid4()),
        organization_id=org.id,
        created_by="user-beat",
        target="https://due.example.com",
        frequency="daily",
        is_active=True,
        next_run_at=now - timedelta(minutes=5),
        run_count=0,
    )
    future_sched = ScanSchedule(
        id=str(uuid.uuid4()),
        organization_id=org.id,
        created_by="user-beat",
        target="https://future.example.com",
        frequency="weekly",
        is_active=True,
        next_run_at=now + timedelta(days=3),
        run_count=0,
    )
    paused_sched = ScanSchedule(
        id=str(uuid.uuid4()),
        organization_id=org.id,
        created_by="user-beat",
        target="https://paused.example.com",
        frequency="daily",
        is_active=False,
        next_run_at=now - timedelta(hours=1),
        run_count=0,
    )
    ssrf_tampered = ScanSchedule(
        id=str(uuid.uuid4()),
        organization_id=org.id,
        created_by="user-beat",
        target="http://169.254.169.254/latest/meta-data/",
        frequency="daily",
        is_active=True,
        next_run_at=now - timedelta(minutes=1),
        run_count=0,
    )
    db_session.add_all([due_sched, future_sched, paused_sched, ssrf_tampered])
    await db_session.commit()

    def _safe_except_metadata(url: str):
        if "169.254.169.254" in url:
            return False, "Blocked link-local metadata IP"
        return True, ""

    with (
        patch(
            "app.services.schedule_service.validate_public_url",
            side_effect=_safe_except_metadata,
        ),
        patch(
            "app.services.schedule_service.fleet_manager.dispatch_scan",
            new=AsyncMock(return_value={"execution_mode": "celery"}),
        ) as mock_dispatch,
    ):
        summary = await dispatch_due_schedules(db_session, now=now)

    assert summary["due_count"] == 2
    assert summary["dispatched"] == 1
    assert summary["skipped"] == 1
    assert mock_dispatch.await_count == 1
    assert mock_dispatch.await_args.kwargs["allow_active_probes"] is False

    await db_session.refresh(due_sched)
    await db_session.refresh(future_sched)
    await db_session.refresh(paused_sched)
    await db_session.refresh(ssrf_tampered)
    assert due_sched.run_count == 1
    assert due_sched.next_run_at is not None
    assert future_sched.run_count == 0
    assert paused_sched.run_count == 0
    assert ssrf_tampered.is_active is False

    # Same beat window deduplicates via idempotency
    due_sched.next_run_at = now - timedelta(seconds=10)
    await db_session.commit()
    with (
        patch(
            "app.services.schedule_service.validate_public_url", return_value=(True, "")
        ),
        patch(
            "app.services.schedule_service.fleet_manager.dispatch_scan",
            new=AsyncMock(return_value={"execution_mode": "celery"}),
        ) as mock_second,
    ):
        dup_summary = await dispatch_due_schedules(db_session, now=now)
    assert dup_summary["dispatched"] == 0
    assert dup_summary["results"][0]["status"] == "already_dispatched"
    assert mock_second.await_count == 0

    # Verify Celery Beat schedule registers the dispatch task
    assert "dispatch-due-scan-schedules" in celery_app.conf.beat_schedule
    assert (
        celery_app.conf.beat_schedule["dispatch-due-scan-schedules"]["task"]
        == "SageAI.dispatch_due_schedules"
    )
    created_scan = (
        await db_session.execute(
            select(Scan).where(
                Scan.organization_id == org.id,
                Scan.scan_type == "scheduled_passive",
            )
        )
    ).scalar_one_or_none()
    assert created_scan is not None
