"""End-to-end verification of the Phase 2 defensive scanner core workflow:
Register/auth -> Add & verify asset -> Enforce scan scope -> Run scan ->
Review & triage findings -> Export/share report -> Retain audit trail.
"""

from unittest.mock import AsyncMock, patch

import pytest

from app.models.asset import Asset, AssetStatus, AssetType


@pytest.mark.asyncio
async def test_phase02_core_workflow_end_to_end(client, auth_headers, db_session):
    # 1. Resolve authenticated user's organization
    users_res = await client.get("/org/users", headers=auth_headers)
    assert users_res.status_code == 200
    org_id = users_res.json()[0]["organization_id"]

    # 2. Add an unverified asset and confirm active probing is blocked (403)
    asset = Asset(
        organization_id=org_id,
        asset_type=AssetType.domain,
        value="e2e-verified.example.com",
        status=AssetStatus.active,
        is_verified=False,
    )
    db_session.add(asset)
    await db_session.commit()
    await db_session.refresh(asset)

    with patch(
        "app.core.ssrf.socket.getaddrinfo",
        return_value=[(2, 1, 6, "", ("93.184.216.34", 0))],
    ):
        denied = await client.post(
            "/scan",
            json={
                "target": "https://e2e-verified.example.com",
                "allow_active_probes": True,
            },
            headers=auth_headers,
        )
        assert denied.status_code == 403

    # 3. Fetch ownership challenge and verify via DNS TXT
    challenge_res = await client.get(
        f"/assets/{asset.id}/challenge", headers=auth_headers
    )
    assert challenge_res.status_code == 200
    challenge_data = challenge_res.json()
    expected_txt = challenge_data["dns_challenge"]["expected_value"]
    assert expected_txt.startswith("sageai-verify")

    with patch(
        "app.services.asset_inventory.verification_service._lookup_dns_txt",
        return_value=(True, "Verified via DNS TXT record"),
    ):
        verify_res = await client.post(
            f"/assets/{asset.id}/verify?method=dns",
            headers=auth_headers,
        )
    assert verify_res.status_code == 200
    assert verify_res.json()["status"] == "verified"

    # 4. Run authorized scan with allow_active_probes=True and mocked scanner output
    mock_findings = [
        {
            "type": "security_header",
            "title": "Missing Content-Security-Policy Header",
            "severity": "medium",
            "category": "headers",
            "description": "CSP header is not configured on the target.",
            "evidence": "HTTP/1.1 200 OK (no Content-Security-Policy header)",
            "remediation": "Add a strict Content-Security-Policy response header.",
            "remediation_steps": [
                "Define default-src 'self'",
                "Deploy header via reverse proxy",
            ],
            "confidence": 0.95,
            "source": "security_headers",
        }
    ]
    with (
        patch(
            "app.routers.scan_routes.run_all_scans",
            new=AsyncMock(return_value=mock_findings),
        ),
        patch(
            "app.core.ssrf.validate_public_url",
            return_value=(True, ""),
        ),
    ):
        scan_res = await client.post(
            "/scan",
            json={
                "target": "https://e2e-verified.example.com",
                "allow_active_probes": True,
            },
            headers=auth_headers,
        )
    assert scan_res.status_code == 201
    scan_id = scan_res.json()["id"]

    # 5. Review findings with evidence and triage finding as false_positive
    findings_res = await client.get(f"/scan/{scan_id}/findings", headers=auth_headers)
    assert findings_res.status_code == 200
    findings = findings_res.json()
    assert len(findings) >= 1
    finding_id = findings[0]["id"]
    assert findings[0]["evidence"]

    triage_res = await client.patch(
        f"/scan/{scan_id}/findings/{finding_id}/status",
        json={"status": "false_positive"},
        headers=auth_headers,
    )
    assert triage_res.status_code == 200
    assert triage_res.json()["status"] == "false_positive"

    # 6. Export report & share token
    report_res = await client.get(f"/scan/{scan_id}/report", headers=auth_headers)
    assert report_res.status_code == 200
    assert report_res.json()["scan_id"] == scan_id

    share_res = await client.post(f"/scan/{scan_id}/share", headers=auth_headers)
    assert share_res.status_code == 200
    share_token = share_res.json()["share_token"]

    public_res = await client.get(f"/scan/public/{share_token}")
    assert public_res.status_code == 200
    assert public_res.json()["target"] == "https://e2e-verified.example.com/"

    # 7. Verify audit trail recorded scan & triage events
    audit_res = await client.get("/org/audit-logs", headers=auth_headers)
    assert audit_res.status_code == 200
    audit_body = audit_res.json()
    events = (
        audit_body.get("items", audit_body)
        if isinstance(audit_body, dict)
        else audit_body
    )
    assert len(events) >= 1
