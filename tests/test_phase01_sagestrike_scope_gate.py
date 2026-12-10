"""Phase 1 SageStrike attack-surface & scope guardrail tests."""

import socket
from unittest.mock import AsyncMock, patch

import pytest

from sagestrike.exploit_engine import (
    ExploitContext,
    ExploitFramework,
    ExploitStatus,
)


@pytest.mark.asyncio
async def test_sagestrike_disabled_by_default_and_safe_mode_does_not_bypass_gate():
    fw = ExploitFramework()
    assert fw.enabled is False

    plugin = fw.plugins["SQLInjectionExploit"]
    with patch.object(plugin, "check_vulnerable", new_callable=AsyncMock) as mock_check:
        ctx = ExploitContext(
            target="example.com",
            port=443,
            service="https",
            safe_mode=True,
            authorized=False,
            allow_active_payloads=False,
            authorized_scope=["example.com"],
        )
        res = await fw.run_exploit("SQLInjectionExploit", ctx)
        assert res.status == ExploitStatus.BLOCKED
        assert res.success is False
        assert "disabled by default" in (res.error_message or "").lower()
        assert mock_check.await_count == 0

        batch = await fw.scan_and_exploit(ctx)
        assert len(batch) == 1
        assert batch[0].status == ExploitStatus.BLOCKED
        assert mock_check.await_count == 0


@pytest.mark.asyncio
async def test_sagestrike_blocks_unscoped_private_and_wildcard_targets():
    fw = ExploitFramework(enabled=True)
    plugin = fw.plugins["SQLInjectionExploit"]

    with patch.object(plugin, "check_vulnerable", new_callable=AsyncMock) as mock_check:
        # 1. Missing explicit authorization / allow_active_payloads opt-in
        unauth_ctx = ExploitContext(
            target="example.com",
            port=443,
            service="https",
            safe_mode=True,
            authorized=False,
            allow_active_payloads=True,
            authorized_scope=["example.com"],
        )
        assert (
            await fw.run_exploit("SQLInjectionExploit", unauth_ctx)
        ).status == ExploitStatus.BLOCKED

        # 2. Out-of-scope target rejected
        out_of_scope = ExploitContext(
            target="unrelated.com",
            port=443,
            service="https",
            authorized=True,
            allow_active_payloads=True,
            authorized_scope=["example.com"],
        )
        res_scope = await fw.run_exploit("SQLInjectionExploit", out_of_scope)
        assert res_scope.status == ExploitStatus.BLOCKED
        assert "out of authorized" in (res_scope.error_message or "").lower()

        # 3. Wildcard scope rejected
        wildcard_ctx = ExploitContext(
            target="example.com",
            port=443,
            service="https",
            authorized=True,
            allow_active_payloads=True,
            authorized_scope=["*.example.com", "*"],
        )
        assert (
            await fw.run_exploit("SQLInjectionExploit", wildcard_ctx)
        ).status == ExploitStatus.BLOCKED

        # 4. Private/IMDS targets rejected by SSRF guard even if listed in scope
        imds_ctx = ExploitContext(
            target="169.254.169.254",
            port=80,
            service="http",
            authorized=True,
            allow_active_payloads=True,
            authorized_scope=["169.254.169.254"],
        )
        res_ssrf = await fw.run_exploit("SQLInjectionExploit", imds_ctx)
        assert res_ssrf.status == ExploitStatus.BLOCKED
        assert "ssrf" in (res_ssrf.error_message or "").lower()

        # 5. Unresolvable host fails closed
        with patch(
            "app.core.ssrf.socket.getaddrinfo",
            side_effect=socket.gaierror("NXDOMAIN"),
        ):
            nx_ctx = ExploitContext(
                target="missing.example.invalid",
                port=443,
                service="https",
                authorized=True,
                allow_active_payloads=True,
                authorized_scope=["missing.example.invalid"],
            )
            assert (
                await fw.run_exploit("SQLInjectionExploit", nx_ctx)
            ).status == ExploitStatus.BLOCKED

        assert mock_check.await_count == 0


@pytest.mark.asyncio
async def test_sagestrike_runs_when_explicitly_enabled_authorized_and_in_scope():
    fw = ExploitFramework(enabled=True)
    plugin = fw.plugins["SQLInjectionExploit"]

    with (
        patch(
            "app.core.ssrf.socket.getaddrinfo",
            return_value=[
                (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("93.184.216.34", 0))
            ],
        ),
        patch.object(
            plugin, "check_vulnerable", new_callable=AsyncMock, return_value=False
        ) as mock_check,
    ):
        ctx = ExploitContext(
            target="staging.example.com",
            port=443,
            service="https",
            authorized=True,
            allow_active_payloads=True,
            authorized_scope=["example.com"],
        )
        res = await fw.run_exploit("SQLInjectionExploit", ctx)
        assert res.status == ExploitStatus.BLOCKED
        assert mock_check.await_count == 1
