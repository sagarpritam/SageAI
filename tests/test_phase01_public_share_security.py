"""Phase 1 public share token security tests:
1. Public finding redaction (blocks raw evidence, credentials, emails, internal IPs/hosts, org IDs)
2. Token expiry enforcement on /scan/public/{token} and /badge/scan/{token}
3. Token revocation (DELETE /scan/{id}/share) & cross-tenant revocation denial
4. Audit logging for share creation, access, and revocation
"""

import uuid
from datetime import datetime, timedelta, timezone

import pytest
from sqlalchemy import select

from app.models.organization import Organization
from app.models.scan import Scan
from app.models.user import User


async def _register_org_and_headers(client, db_session, prefix: str):
    uid = uuid.uuid4().hex[:8]
    email = f"{prefix}_{uid}@example.com"
    password = "SecurePassword123!"
    org_name = f"Org_{prefix}_{uid}"

    await client.post(
        "/auth/register",
        json={"email": email, "password": password, "organization_name": org_name},
    )
    login = await client.post(
        "/auth/login", json={"email": email, "password": password}
    )
    headers = {"Authorization": f"Bearer {login.json()['access_token']}"}
    org = (
        await db_session.execute(
            select(Organization).where(Organization.name == org_name)
        )
    ).scalar_one()
    user = (
        (await db_session.execute(select(User).where(User.organization_id == org.id)))
        .scalars()
        .first()
    )
    return headers, org, user


@pytest.mark.asyncio
async def test_public_share_redacts_evidence_secrets_pii_and_internal_metadata(
    client, db_session
):
    headers, org, user = await _register_org_and_headers(client, db_session, "pub_red")

    scan = Scan(
        id=str(uuid.uuid4()),
        organization_id=org.id,
        user_id=user.id,
        target="https://public-redact.example.com",
        status="completed",
        risk_score=75,
        risk_level="High",
    )
    scan.set_findings(
        [
            {
                "type": "Exposed Debug Endpoint for admin@secret-corp.com",
                "severity": "High",
                "description": (
                    "Leaked Bearer topsecret_token_99999 and AKIAIOSFODNN7EXAMPLE "
                    "on internal host worker01.internal (10.0.4.12) contacting "
                    "devops@private-mail.com and IMDS 169.254.169.254"
                ),
                "evidence": "Authorization: Bearer super_raw_secret_evidence_token",
                "data": {"aws_secret": "RAW_SENSITIVE_PAYLOAD"},
                "notes": "Internal ticket SEC-404 do not disclose",
                "assigned_to": "analyst@internal.corp",
                "source": "http_scanner",
                "confidence": "confirmed",
            }
        ]
    )
    db_session.add(scan)
    await db_session.commit()

    share_res = await client.post(
        f"/scan/{scan.id}/share",
        json={"expires_in_hours": 24},
        headers=headers,
    )
    assert share_res.status_code == 200
    token = share_res.json()["share_token"]
    assert share_res.json()["expires_at"]

    pub_res = await client.get(f"/scan/public/{token}")
    assert pub_res.status_code == 200
    body = pub_res.json()
    body_text = pub_res.text

    # Must NOT expose scan ID, org ID, user ID, evidence, data, notes, secrets, emails, or internal IPs
    assert "id" not in body
    assert org.id not in body_text
    assert user.id not in body_text
    assert "super_raw_secret_evidence_token" not in body_text
    assert "RAW_SENSITIVE_PAYLOAD" not in body_text
    assert "SEC-404" not in body_text
    assert "AKIAIOSFODNN7EXAMPLE" not in body_text
    assert "topsecret_token_99999" not in body_text
    assert "admin@secret-corp.com" not in body_text
    assert "devops@private-mail.com" not in body_text
    assert "10.0.4.12" not in body_text
    assert "169.254.169.254" not in body_text
    assert "worker01.internal" not in body_text

    assert len(body["findings"]) == 1
    public_finding = body["findings"][0]
    assert "evidence" not in public_finding
    assert "data" not in public_finding
    assert "notes" not in public_finding
    assert "[REDACTED_SECRET]" in public_finding["reasoning"]
    assert "[REDACTED_EMAIL]" in public_finding["name"]


@pytest.mark.asyncio
async def test_public_share_expiry_and_revocation_enforced(client, db_session):
    headers_a, org_a, user_a = await _register_org_and_headers(
        client, db_session, "pub_a"
    )
    headers_b, _, _ = await _register_org_and_headers(client, db_session, "pub_b")

    scan = Scan(
        id=str(uuid.uuid4()),
        organization_id=org_a.id,
        user_id=user_a.id,
        target="https://revoke-test.example.com",
        status="completed",
        risk_score=20,
        risk_level="Low",
    )
    scan.set_findings(
        [{"type": "Missing CSP", "severity": "Low", "description": "Add CSP"}]
    )
    db_session.add(scan)
    await db_session.commit()

    share_res = await client.post(f"/scan/{scan.id}/share", headers=headers_a)
    assert share_res.status_code == 200
    token = share_res.json()["share_token"]

    # Active share works on both public scan & badge endpoints
    assert (await client.get(f"/scan/public/{token}")).status_code == 200
    assert (await client.get(f"/badge/scan/{token}")).status_code == 200

    # Tenant B cannot revoke Tenant A's share link -> 404
    assert (
        await client.delete(f"/scan/{scan.id}/share", headers=headers_b)
    ).status_code == 404

    # Tenant A revokes share link -> public scan & cached badge immediately return 404
    rev_res = await client.delete(f"/scan/{scan.id}/share", headers=headers_a)
    assert rev_res.status_code == 200
    assert rev_res.json()["status"] == "revoked"
    assert (await client.get(f"/scan/public/{token}")).status_code == 404
    assert (await client.get(f"/badge/scan/{token}")).status_code == 404

    # Re-issuing creates a fresh active token; expired tokens are rejected
    share_res2 = await client.post(f"/scan/{scan.id}/share", headers=headers_a)
    assert share_res2.status_code == 200
    token2 = share_res2.json()["share_token"]
    assert token2 != token

    await db_session.refresh(scan)
    scan.share_expires_at = datetime.now(timezone.utc) - timedelta(minutes=5)
    await db_session.commit()
    assert (await client.get(f"/scan/public/{token2}")).status_code == 404

    # Audit trail records share creation, access, and revocation
    logs_res = await client.get("/org/audit-logs", headers=headers_a)
    assert logs_res.status_code == 200
    logs_body = logs_res.json()
    items = (
        logs_body.get("items", logs_body) if isinstance(logs_body, dict) else logs_body
    )
    actions = {item["action"] for item in items}
    assert {
        "SCAN_SHARE_CREATED",
        "SCAN_SHARE_ACCESSED",
        "SCAN_SHARE_REVOKED",
    }.issubset(actions)
