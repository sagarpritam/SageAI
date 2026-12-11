"""Phase 4 tests: cross-rescan finding lifecycle carry-forward, regression reopening, and bulk triage."""

import uuid

import pytest
from sqlalchemy import select

from app.models.audit_log import AuditLog
from app.models.finding import Finding, FindingStatus
from app.models.organization import Organization
from app.models.scan import Scan
from app.models.user import User
from app.services.finding_lifecycle_service import persist_findings_with_lifecycle


async def _create_org_headers(client, db_session, suffix: str):
    email = f"life_{suffix}_{uuid.uuid4().hex[:8]}@example.com"
    org_name = f"LifeOrg-{suffix}-{uuid.uuid4().hex[:6]}"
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
    org = (
        await db_session.execute(
            select(Organization).where(Organization.name == org_name)
        )
    ).scalar_one()
    user = (
        await db_session.execute(select(User).where(User.email == email))
    ).scalar_one()
    return {"Authorization": f"Bearer {login.json()['access_token']}"}, org.id, user.id


@pytest.mark.asyncio
async def test_rescan_carries_forward_suppressed_and_reopens_fixed_with_tenant_isolation(
    client, db_session
):
    _, org_a, user_a = await _create_org_headers(client, db_session, "tenant_a")
    _, org_b, user_b = await _create_org_headers(client, db_session, "tenant_b")

    target = "https://example.com"
    scan_a1 = Scan(
        id=str(uuid.uuid4()),
        organization_id=org_a,
        user_id=user_a,
        target=target,
        status="completed",
    )
    scan_b1 = Scan(
        id=str(uuid.uuid4()),
        organization_id=org_b,
        user_id=user_b,
        target=target,
        status="completed",
    )
    db_session.add_all([scan_a1, scan_b1])
    await db_session.commit()

    base_findings = [
        {
            "title": "Missing CSP Header",
            "severity": "Medium",
            "description": "CSP header missing",
            "source": "http_scanner",
        },
        {
            "title": "Legacy TLS 1.1",
            "severity": "High",
            "description": "Legacy TLS enabled",
            "source": "tls_scanner",
        },
        {
            "title": "Missing X-Frame-Options",
            "severity": "Low",
            "description": "Clickjacking protection absent",
            "source": "http_scanner",
        },
    ]

    rows_a1, _ = await persist_findings_with_lifecycle(
        db_session,
        scan_id=scan_a1.id,
        organization_id=org_a,
        target=target,
        findings_data=base_findings,
    )
    rows_b1, _ = await persist_findings_with_lifecycle(
        db_session,
        scan_id=scan_b1.id,
        organization_id=org_b,
        target=target,
        findings_data=[base_findings[0]],
    )
    await db_session.commit()

    # Analyst triages Tenant A findings
    by_title = {r.title: r for r in rows_a1}
    by_title["Missing CSP Header"].status = FindingStatus.false_positive
    by_title["Missing CSP Header"].notes = "Mitigated at CloudFront WAF"
    by_title["Legacy TLS 1.1"].status = FindingStatus.accepted_risk
    by_title["Legacy TLS 1.1"].notes = "Legacy B2B client exception"
    by_title["Missing X-Frame-Options"].status = FindingStatus.fixed
    await db_session.commit()

    # Tenant B remains unaffected (`new`) even on identical target + fingerprint
    assert rows_b1[0].status == FindingStatus.new

    # Tenant A runs rescan detecting same 3 findings plus 1 brand new finding
    scan_a2 = Scan(
        id=str(uuid.uuid4()),
        organization_id=org_a,
        user_id=user_a,
        target=target,
        status="completed",
    )
    db_session.add(scan_a2)
    await db_session.commit()

    rows_a2, stats = await persist_findings_with_lifecycle(
        db_session,
        scan_id=scan_a2.id,
        organization_id=org_a,
        target=target,
        findings_data=[
            *base_findings,
            {
                "title": "Server Banner Disclosed",
                "severity": "Info",
                "description": "Server header present",
                "source": "http_scanner",
            },
        ],
    )
    await db_session.commit()

    assert stats["carried_forward"] == 2
    assert stats["reopened"] == 1
    assert stats["new"] == 1

    rescan_by_title = {r.title: r for r in rows_a2}
    assert rescan_by_title["Missing CSP Header"].status == FindingStatus.false_positive
    assert "Mitigated at CloudFront WAF" in (
        rescan_by_title["Missing CSP Header"].notes or ""
    )
    assert rescan_by_title["Legacy TLS 1.1"].status == FindingStatus.accepted_risk
    assert "Legacy B2B client exception" in (
        rescan_by_title["Legacy TLS 1.1"].notes or ""
    )
    assert rescan_by_title["Missing X-Frame-Options"].status == FindingStatus.reopened
    assert rescan_by_title["Missing X-Frame-Options"].resolved_at is None
    assert rescan_by_title["Server Banner Disclosed"].status == FindingStatus.new


@pytest.mark.asyncio
async def test_bulk_triage_endpoint_updates_findings_enforces_isolation_and_audits(
    client, db_session
):
    headers_a, org_a, user_a = await _create_org_headers(client, db_session, "bulk_a")
    headers_b, _, _ = await _create_org_headers(client, db_session, "bulk_b")

    scan_a = Scan(
        id=str(uuid.uuid4()),
        organization_id=org_a,
        user_id=user_a,
        target="https://bulk.example.com",
        status="completed",
    )
    db_session.add(scan_a)
    await db_session.commit()

    rows, _ = await persist_findings_with_lifecycle(
        db_session,
        scan_id=scan_a.id,
        organization_id=org_a,
        target="https://bulk.example.com",
        findings_data=[
            {"title": "Header A", "severity": "Low", "description": "Missing A"},
            {"title": "Header B", "severity": "Low", "description": "Missing B"},
        ],
    )
    await db_session.commit()
    f_ids = [r.id for r in rows]

    # Tenant B cannot bulk-update Tenant A findings
    iso_res = await client.patch(
        f"/scan/{scan_a.id}/findings/bulk-status",
        headers=headers_b,
        json={"finding_ids": f_ids, "status": "false_positive"},
    )
    assert iso_res.status_code == 404

    # Invalid lifecycle status rejected with 400
    bad_res = await client.patch(
        f"/scan/{scan_a.id}/findings/bulk-status",
        headers=headers_a,
        json={"finding_ids": f_ids, "status": "not_a_real_status"},
    )
    assert bad_res.status_code == 400

    # Valid bulk triage updates both findings + persists audit log
    ok_res = await client.patch(
        f"/scan/{scan_a.id}/findings/bulk-status",
        headers=headers_a,
        json={
            "finding_ids": f_ids,
            "status": "accepted_risk",
            "notes": "Bulk accepted for legacy subdomain",
        },
    )
    assert ok_res.status_code == 200, ok_res.text
    body = ok_res.json()
    assert body["updated_count"] == 2
    assert body["status"] == "accepted_risk"
    assert all(f["status"] == "accepted_risk" for f in body["findings"])

    for fid in f_ids:
        refreshed = await db_session.get(Finding, fid)
        assert refreshed is not None
        assert refreshed.status == FindingStatus.accepted_risk
        assert refreshed.resolved_at is not None

    audit_row = (
        await db_session.execute(
            select(AuditLog).where(
                AuditLog.organization_id == org_a,
                AuditLog.action == "FINDING_BULK_STATUS_CHANGED",
                AuditLog.resource_id == scan_a.id,
            )
        )
    ).scalar_one_or_none()
    assert audit_row is not None
