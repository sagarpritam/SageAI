"""Phase 4 tests: GDPR retention purge enforcement & DB backup integrity drill."""

import contextlib
import sqlite3
import uuid
from datetime import timedelta

import pytest
from sqlalchemy import select

from app.core.security import create_access_token, hash_password
from app.models.org_invite import OrgInvite
from app.models.organization import Organization
from app.models.scan import Scan
from app.models.user import User
from app.utils.helpers import utc_now
from scripts.verify_backup_and_migrations import verify_sqlite_backup_and_restore


@pytest.mark.asyncio
async def test_gdpr_retention_policy_metadata(client):
    res = await client.get("/gdpr/retention")
    assert res.status_code == 200
    data = res.json()
    assert data["scans_retention_days"] == 90
    assert data["expired_invites_retention_days"] == 30
    assert data["audit_logs_retention_days"] == 365
    assert data["deletion_sla_days"] == 30


@pytest.mark.asyncio
async def test_retention_purge_dry_run_execution_and_tenant_isolation(
    client, auth_headers, db_session
):
    users_res = await client.get("/org/users", headers=auth_headers)
    assert users_res.status_code == 200
    me = users_res.json()[0]
    org_id = me["organization_id"]
    user_id = me["id"]

    # Non-admin member cannot invoke retention purge
    member_token = create_access_token(
        {"sub": user_id, "email": me["email"], "org": org_id, "role": "member"}
    )
    denied = await client.post(
        "/gdpr/retention/purge",
        json={"retention_days": 30, "dry_run": True},
        headers={"Authorization": f"Bearer {member_token}"},
    )
    assert denied.status_code == 403

    old_ts = utc_now() - timedelta(days=45)
    recent_ts = utc_now() - timedelta(days=2)

    old_scan = Scan(
        id=str(uuid.uuid4()),
        target="https://old.example.com",
        status="completed",
        user_id=user_id,
        organization_id=org_id,
        created_at=old_ts,
    )
    recent_scan = Scan(
        id=str(uuid.uuid4()),
        target="https://recent.example.com",
        status="completed",
        user_id=user_id,
        organization_id=org_id,
        created_at=recent_ts,
    )
    expired_invite = OrgInvite(
        id=str(uuid.uuid4()),
        organization_id=org_id,
        email="expired-old@example.com",
        role="member",
        token_hash=uuid.uuid4().hex,
        status="expired",
        expires_at=old_ts,
        created_at=old_ts,
    )

    # Other tenant's old scan must never be deleted
    other_org = Organization(id=str(uuid.uuid4()), name="Other Tenant")
    other_user = User(
        id=str(uuid.uuid4()),
        email=f"other_{uuid.uuid4().hex[:6]}@example.com",
        password_hash=hash_password("StrongPassword123!"),
        organization_id=other_org.id,
        role="admin",
    )
    other_old_scan = Scan(
        id=str(uuid.uuid4()),
        target="https://other.example.com",
        status="completed",
        user_id=other_user.id,
        organization_id=other_org.id,
        created_at=old_ts,
    )

    db_session.add_all(
        [old_scan, recent_scan, expired_invite, other_org, other_user, other_old_scan]
    )
    await db_session.commit()

    # Dry run reports counts without deleting
    dry_res = await client.post(
        "/gdpr/retention/purge",
        json={"retention_days": 30, "dry_run": True},
        headers=auth_headers,
    )
    assert dry_res.status_code == 200
    assert dry_res.json()["status"] == "dry_run"
    assert dry_res.json()["scans_affected"] >= 1
    assert dry_res.json()["invites_affected"] >= 1

    # Execute purge
    exec_res = await client.post(
        "/gdpr/retention/purge",
        json={"retention_days": 30, "dry_run": False},
        headers=auth_headers,
    )
    assert exec_res.status_code == 200
    assert exec_res.json()["status"] == "purged"
    assert exec_res.json()["scans_affected"] >= 1
    assert exec_res.json()["invites_affected"] >= 1

    # Verify old_scan and expired_invite removed, recent_scan and other_old_scan intact
    assert (
        await db_session.execute(select(Scan).where(Scan.id == old_scan.id))
    ).scalar_one_or_none() is None
    assert (
        await db_session.execute(
            select(OrgInvite).where(OrgInvite.id == expired_invite.id)
        )
    ).scalar_one_or_none() is None
    assert (
        await db_session.execute(select(Scan).where(Scan.id == recent_scan.id))
    ).scalar_one_or_none() is not None
    assert (
        await db_session.execute(select(Scan).where(Scan.id == other_old_scan.id))
    ).scalar_one_or_none() is not None

    logs_res = await client.get(
        "/org/audit-logs?action=RETENTION_PURGE_EXECUTED", headers=auth_headers
    )
    assert logs_res.status_code == 200
    assert len(logs_res.json()) >= 1


def test_verify_sqlite_backup_and_restore(tmp_path):
    db_file = tmp_path / "test_backup.db"
    with contextlib.closing(sqlite3.connect(db_file)) as conn:
        conn.execute("CREATE TABLE health (id INTEGER PRIMARY KEY, ok INTEGER);")
        conn.execute("INSERT INTO health (ok) VALUES (1);")
        conn.commit()

    assert verify_sqlite_backup_and_restore(db_file) is True
