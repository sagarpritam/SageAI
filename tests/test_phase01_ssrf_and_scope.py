"""Phase 1 security tests: SSRF redirect/DNS defense & safe scan scope gating."""

import socket
from unittest.mock import AsyncMock, patch

import httpx
import pytest

from app.core.ssrf import (
    SSRFBlockedError,
    create_safe_async_client,
    validate_public_url,
)
from app.models.asset import Asset, AssetStatus, AssetType


def test_validate_public_url_blocks_restricted_targets():
    unsafe_urls = [
        "http://127.0.0.1:8000/admin",
        "http://169.254.169.254/latest/meta-data/",
        "http://10.0.0.5/internal",
        "http://metadata.google.internal/computeMetadata/v1/",
        "http://service.internal/health",
        "http://printer.local/",
        "file:///etc/passwd",
        "http://[::ffff:127.0.0.1]/",
        "http://[64:ff9b::169.254.169.254]/",
    ]
    for url in unsafe_urls:
        ok, reason = validate_public_url(url)
        assert ok is False, f"Expected SSRF block for {url}"
        assert reason

    with patch(
        "app.core.ssrf.socket.getaddrinfo",
        return_value=[(socket.AF_INET, socket.SOCK_STREAM, 6, "", ("127.0.0.1", 0))],
    ):
        ok, reason = validate_public_url("https://rebind.example.com/")
        assert ok is False
        assert "127.0.0.1" in reason


@pytest.mark.asyncio
async def test_safe_async_client_blocks_redirect_to_metadata():
    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.host == "public.example.com":
            return httpx.Response(
                302,
                headers={"Location": "http://169.254.169.254/latest/meta-data/"},
            )
        return httpx.Response(200, text="should-never-reach")

    with patch("app.core.ssrf.socket.getaddrinfo", side_effect=socket.gaierror):
        async with create_safe_async_client(
            transport=httpx.MockTransport(handler), follow_redirects=True
        ) as client:
            with pytest.raises(SSRFBlockedError):
                await client.get("https://public.example.com/")


@pytest.mark.asyncio
async def test_scan_active_probes_require_verified_asset(
    client, auth_headers, db_session
):
    # Unverified target with allow_active_probes=True is rejected with 403
    denied = await client.post(
        "/scan",
        json={"target": "https://unverified.example.com", "allow_active_probes": True},
        headers=auth_headers,
    )
    assert denied.status_code == 403
    assert "verified asset ownership" in denied.json()["detail"].lower()

    # Default passive scan (allow_active_probes=False) succeeds without active XSS/SQLi
    with patch(
        "app.routers.scan_routes.run_all_scans",
        new=AsyncMock(return_value=[]),
    ) as mock_run:
        passive = await client.post(
            "/scan",
            json={"target": "https://unverified.example.com"},
            headers=auth_headers,
        )
    assert passive.status_code == 201
    assert mock_run.await_count == 1
    assert mock_run.call_args.kwargs["allow_active_probes"] is False

    # Create & verify an asset for the org, then allow_active_probes=True is permitted
    users_res = await client.get("/org/users", headers=auth_headers)
    assert users_res.status_code == 200
    org_id = users_res.json()[0]["organization_id"]

    db_session.add(
        Asset(
            organization_id=org_id,
            asset_type=AssetType.domain,
            value="verified-scope.example.com",
            status=AssetStatus.active,
            is_verified=True,
        )
    )
    await db_session.commit()

    with patch(
        "app.routers.scan_routes.run_all_scans",
        new=AsyncMock(return_value=[]),
    ) as mock_run_verified:
        active = await client.post(
            "/scan",
            json={
                "target": "https://verified-scope.example.com",
                "allow_active_probes": True,
            },
            headers=auth_headers,
        )
    assert active.status_code == 201
    assert mock_run_verified.await_count == 1
    assert mock_run_verified.call_args.kwargs["allow_active_probes"] is True
