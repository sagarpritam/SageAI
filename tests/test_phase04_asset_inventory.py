"""Phase 4 tests: asset discovery SSRF protection, filtering, and formula-safe export."""

import csv
import io
import json
import uuid
from unittest.mock import AsyncMock, patch

import pytest
from sqlalchemy import select

from app.models.asset import Asset, AssetStatus, AssetType
from app.models.audit_log import AuditLog
from app.models.organization import Organization
from app.services.asset_inventory.asset_discovery_service import _probe_http


async def _register_user(client, db_session, suffix: str):
    email = f"assets_{suffix}_{uuid.uuid4().hex[:8]}@example.com"
    org_name = f"AssetsOrg-{suffix}-{uuid.uuid4().hex[:6]}"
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
    org = (
        await db_session.execute(
            select(Organization).where(Organization.name == org_name)
        )
    ).scalar_one()
    return {"Authorization": f"Bearer {token}"}, org.id


@pytest.mark.asyncio
async def test_asset_discovery_blocks_ssrf_and_audits_valid_target(client, db_session):
    headers, org_id = await _register_user(client, db_session, "ssrf")

    for bad_target in (
        "127.0.0.1",
        "http://169.254.169.254/latest/meta-data/",
        "http://localhost:8000",
        "ftp://example.com",
    ):
        for route in ("/assets/discover", "/assets/discover/sync"):
            res = await client.post(route, headers=headers, json={"target": bad_target})
            assert res.status_code == 400, f"{route} should reject {bad_target}"

    # Direct HTTP probe against private/metadata IP fails closed without network I/O
    for restricted_host in ("127.0.0.1", "169.254.169.254", "localhost"):
        status, title, techs = await _probe_http(restricted_host)
        assert (status, title, techs) == (None, None, [])

    with (
        patch("app.core.ssrf.validate_public_url", return_value=(True, "")),
        patch(
            "app.routers.asset_routes._run_discovery_background",
            new=AsyncMock(return_value=None),
        ),
    ):
        ok_res = await client.post(
            "/assets/discover",
            headers=headers,
            json={"target": "https://app.example.com/path"},
        )
    assert ok_res.status_code == 200, ok_res.text
    assert ok_res.json()["target"] == "app.example.com"

    audit_row = (
        await db_session.execute(
            select(AuditLog).where(
                AuditLog.organization_id == org_id,
                AuditLog.action == "ASSET_DISCOVERY_STARTED",
                AuditLog.resource_id == "app.example.com",
            )
        )
    ).scalar_one_or_none()
    assert audit_row is not None


@pytest.mark.asyncio
async def test_asset_inventory_filtering_search_and_formula_safe_export(
    client, db_session
):
    headers_a, org_a = await _register_user(client, db_session, "filter_a")
    headers_b, org_b = await _register_user(client, db_session, "filter_b")

    db_session.add_all(
        [
            Asset(
                id=str(uuid.uuid4()),
                organization_id=org_a,
                asset_type=AssetType.domain,
                value="api.example.com",
                risk_level="High",
                risk_score=72.0,
                status=AssetStatus.active,
                is_verified=True,
                verification_method="dns",
            ),
            Asset(
                id=str(uuid.uuid4()),
                organization_id=org_a,
                asset_type=AssetType.subdomain,
                value="=cmd('calc').example.com",
                risk_level="Low",
                risk_score=10.0,
                status=AssetStatus.active,
                is_verified=False,
            ),
            Asset(
                id=str(uuid.uuid4()),
                organization_id=org_a,
                asset_type=AssetType.subdomain,
                value="admin.example.com",
                risk_level="Critical",
                risk_score=95.0,
                status=AssetStatus.active,
                is_verified=True,
                verification_method="http",
            ),
            Asset(
                id=str(uuid.uuid4()),
                organization_id=org_b,
                asset_type=AssetType.domain,
                value="secret.tenant-b.example",
                risk_level="Critical",
                risk_score=99.0,
                status=AssetStatus.active,
                is_verified=True,
            ),
        ]
    )
    await db_session.commit()

    verified_res = await client.get("/assets?is_verified=true", headers=headers_a)
    assert verified_res.status_code == 200
    assert {a["value"] for a in verified_res.json()} == {
        "api.example.com",
        "admin.example.com",
    }

    crit_res = await client.get("/assets?risk_level=Critical", headers=headers_a)
    assert crit_res.status_code == 200
    assert [a["value"] for a in crit_res.json()] == ["admin.example.com"]

    search_res = await client.get("/assets?q=api", headers=headers_a)
    assert search_res.status_code == 200
    assert [a["value"] for a in search_res.json()] == ["api.example.com"]

    # CSV export enforces tenant scope & formula injection escaping
    csv_res = await client.get("/assets/export?format=csv", headers=headers_a)
    assert csv_res.status_code == 200
    assert "text/csv" in csv_res.headers["content-type"]
    rows = list(csv.reader(io.StringIO(csv_res.text)))
    exported_values = {r[1] for r in rows[1:]}
    assert "'=cmd('calc').example.com" in exported_values
    assert "secret.tenant-b.example" not in exported_values

    # JSON export + invalid format rejection
    json_res = await client.get(
        "/assets/export?format=json&is_verified=true", headers=headers_a
    )
    assert json_res.status_code == 200
    payload = json.loads(json_res.text)
    assert payload["count"] == 2

    bad_res = await client.get("/assets/export?format=xml", headers=headers_a)
    assert bad_res.status_code == 400
    assert (
        await client.get("/assets/export?format=csv", headers=headers_b)
    ).status_code == 200
