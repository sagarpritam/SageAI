"""Scan endpoint tests."""

import pytest


@pytest.mark.asyncio
async def test_run_scan(client, auth_headers):
    r = await client.post(
        "/scan", json={"target": "https://example.com"}, headers=auth_headers
    )
    assert r.status_code == 201
    data = r.json()
    assert data["status"] in ("completed", "failed")
    assert "risk_summary" in data
    assert "findings" in data


@pytest.mark.asyncio
async def test_get_scan_by_id(client, auth_headers):
    r = await client.post(
        "/scan", json={"target": "https://example.com"}, headers=auth_headers
    )
    scan_id = r.json()["id"]
    r = await client.get(f"/scan/{scan_id}", headers=auth_headers)
    assert r.status_code == 200
    assert r.json()["id"] == scan_id


@pytest.mark.asyncio
async def test_list_scans(client, auth_headers):
    await client.post(
        "/scan", json={"target": "https://example.com"}, headers=auth_headers
    )
    r = await client.get("/scans", headers=auth_headers)
    assert r.status_code == 200
    assert isinstance(r.json(), list)
    assert len(r.json()) >= 1


@pytest.mark.asyncio
async def test_scan_requires_auth(client):
    r = await client.post("/scan", json={"target": "https://example.com"})
    assert r.status_code == 401


@pytest.mark.asyncio
async def test_finding_evidence_remediation_and_false_positive_triage(
    client, auth_headers
):
    from unittest.mock import AsyncMock, patch

    fake_findings = [
        {
            "type": "Missing Security Headers",
            "description": "Strict-Transport-Security missing",
            "severity": "Medium",
            "missing_headers": ["Strict-Transport-Security"],
            "recommendation": "Add Strict-Transport-Security header with max-age=31536000.",
        }
    ]
    with patch(
        "app.routers.scan_routes.run_all_scans",
        new=AsyncMock(return_value=fake_findings),
    ):
        scan_res = await client.post(
            "/scan", json={"target": "https://example.com"}, headers=auth_headers
        )
    assert scan_res.status_code == 201
    scan_id = scan_res.json()["id"]

    findings_res = await client.get(f"/scan/{scan_id}/findings", headers=auth_headers)
    assert findings_res.status_code == 200
    items = findings_res.json()
    assert len(items) >= 1
    first = items[0]
    assert first["remediation_steps"]
    assert first["evidence"]
    assert "Strict-Transport-Security" in first["evidence"]

    triage_res = await client.patch(
        f"/scan/{scan_id}/findings/{first['id']}/status",
        json={"status": "false_positive", "notes": "Handled at CDN edge"},
        headers=auth_headers,
    )
    assert triage_res.status_code == 200
    assert triage_res.json()["status"] == "false_positive"
    assert triage_res.json()["resolved_at"] is not None


@pytest.mark.asyncio
async def test_idempotent_scan_cancellation(client, auth_headers):
    from unittest.mock import AsyncMock, patch

    with patch(
        "app.services.worker.fleet_manager.fleet_manager.dispatch_scan",
        new=AsyncMock(return_value=None),
    ):
        scan_res = await client.post(
            "/scan",
            json={"target": "https://example.com", "async_mode": True},
            headers=auth_headers,
        )
    assert scan_res.status_code == 201
    scan_id = scan_res.json()["id"]

    c1 = await client.post(f"/scan/{scan_id}/cancel", headers=auth_headers)
    assert c1.status_code == 200
    assert c1.json()["status"] == "cancelled"

    # Repeating cancel on an already-cancelled scan is idempotent
    c2 = await client.post(f"/scan/{scan_id}/cancel", headers=auth_headers)
    assert c2.status_code == 200
    assert c2.json()["status"] == "cancelled"

    missing = await client.post(
        "/scan/nonexistent-scan-id/cancel", headers=auth_headers
    )
    assert missing.status_code == 404
