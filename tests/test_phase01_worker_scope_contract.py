"""Phase 1 worker & Celery job contract security tests:
1. Cross-tenant worker execution denial
2. Active-probe re-validation in FleetManager & Celery task
3. Idempotent finding persistence across retries
"""

import asyncio
import socket
import uuid
from unittest.mock import AsyncMock, patch

import pytest
from sqlalchemy import select

from app.models.asset import Asset, AssetStatus, AssetType
from app.models.finding import Finding
from app.models.scan import Scan
from app.services.worker.fleet_manager import fleet_manager
from app.tasks import run_scan_task


async def _create_tenant_and_scan(
    client, db_session, prefix: str, target: str = "https://worker-scope.example.com"
):
    uid = uuid.uuid4().hex[:8]
    email = f"{prefix}_{uid}@sageai.com"
    password = "SecurePassword123!"
    org_name = f"Org_{prefix}_{uid}"

    reg_res = await client.post(
        "/auth/register",
        json={"email": email, "password": password, "organization_name": org_name},
    )
    assert reg_res.status_code in (200, 201)
    login_res = await client.post(
        "/auth/login", json={"email": email, "password": password}
    )
    assert login_res.status_code == 200
    headers = {"Authorization": f"Bearer {login_res.json()['access_token']}"}
    users_res = await client.get("/org/users", headers=headers)
    user_info = users_res.json()[0]
    org_id = user_info["organization_id"]
    user_id = user_info["id"]

    scan = Scan(
        id=str(uuid.uuid4()),
        organization_id=org_id,
        user_id=user_id,
        target=target,
        status="queued",
    )
    db_session.add(scan)
    await db_session.commit()
    return org_id, scan


@pytest.mark.asyncio
async def test_worker_denies_cross_tenant_scan_and_unverified_active_probes(
    client, db_session
):
    org_a_id, scan_a = await _create_tenant_and_scan(client, db_session, "worker_a")
    org_b_id, _ = await _create_tenant_and_scan(client, db_session, "worker_b")

    with (
        patch(
            "app.core.ssrf.socket.getaddrinfo",
            return_value=[
                (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("93.184.216.34", 0))
            ],
        ),
        patch(
            "app.services.scanner_service.run_all_scans", new_callable=AsyncMock
        ) as mock_scan,
    ):
        # 1. Cross-tenant worker invocation (Org B tries to run Org A's scan_id) -> denied
        await fleet_manager._execute_scan_worker(
            scan_a.id,
            scan_a.target,
            org_b_id,
            session=db_session,
        )
        assert mock_scan.await_count == 0
        await db_session.refresh(scan_a)
        assert scan_a.status == "queued"

        # 2. Same tenant requests allow_active_probes=True on unverified domain -> denied
        await fleet_manager._execute_scan_worker(
            scan_a.id,
            scan_a.target,
            org_a_id,
            allow_active_probes=True,
            session=db_session,
        )
        assert mock_scan.await_count == 0

        # 3. Verify asset for Org A -> allow_active_probes=True is forwarded cleanly
        db_session.add(
            Asset(
                organization_id=org_a_id,
                asset_type=AssetType.domain,
                value="worker-scope.example.com",
                status=AssetStatus.active,
                is_verified=True,
            )
        )
        await db_session.commit()

        mock_scan.return_value = [
            {
                "type": "Missing Security Headers",
                "severity": "Medium",
                "description": "Missing CSP",
                "evidence": "HTTP/1.1 200 OK",
            }
        ]
        await fleet_manager._execute_scan_worker(
            scan_a.id,
            scan_a.target,
            org_a_id,
            allow_active_probes=True,
            session=db_session,
        )
        assert mock_scan.await_count == 1
        assert mock_scan.call_args.kwargs["allow_active_probes"] is True
        await db_session.refresh(scan_a)
        assert scan_a.status == "completed"
        assert scan_a.is_authorized is True


@pytest.mark.asyncio
async def test_celery_task_enforces_scope_forwards_probes_and_is_idempotent(
    client, db_session
):
    org_id, scan = await _create_tenant_and_scan(
        client, db_session, "celery_scope", target="https://celery-scope.example.com"
    )
    wrong_org_id, _ = await _create_tenant_and_scan(client, db_session, "celery_other")

    sample_findings = [
        {
            "type": "Missing HSTS",
            "severity": "Medium",
            "description": "Strict-Transport-Security absent",
            "evidence": "HTTP/1.1 200 OK",
        }
    ]

    with (
        patch(
            "app.core.ssrf.socket.getaddrinfo",
            return_value=[
                (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("93.184.216.34", 0))
            ],
        ),
        patch(
            "app.services.scanner_service.run_all_scans",
            new_callable=AsyncMock,
            return_value=sample_findings,
        ) as mock_scan,
    ):
        # 1. Wrong org in Celery task -> denied, scanner never invoked
        denied_res = await asyncio.to_thread(
            run_scan_task,
            scan.id,
            scan.target,
            wrong_org_id,
            allow_active_probes=False,
        )
        assert denied_res["status"] == "denied"
        assert mock_scan.await_count == 0

        # 2. Unverified target with allow_active_probes=True in Celery -> denied
        denied_probe = await asyncio.to_thread(
            run_scan_task,
            scan.id,
            scan.target,
            org_id,
            allow_active_probes=True,
        )
        assert denied_probe["status"] == "denied"
        assert mock_scan.await_count == 0

        # 3. Verify asset, then execute Celery task twice (retry simulation) -> idempotent findings
        db_session.add(
            Asset(
                organization_id=org_id,
                asset_type=AssetType.domain,
                value="celery-scope.example.com",
                status=AssetStatus.active,
                is_verified=True,
            )
        )
        await db_session.commit()

        res1 = await asyncio.to_thread(
            run_scan_task,
            scan.id,
            scan.target,
            org_id,
            allow_active_probes=True,
        )
        assert res1["status"] == "completed"
        assert mock_scan.call_args.kwargs["allow_active_probes"] is True

        res2 = await asyncio.to_thread(
            run_scan_task,
            scan.id,
            scan.target,
            org_id,
            allow_active_probes=True,
        )
        assert res2["status"] == "completed"

        db_findings = (
            (
                await db_session.execute(
                    select(Finding).where(Finding.scan_id == scan.id)
                )
            )
            .scalars()
            .all()
        )
        assert len(db_findings) == 1
