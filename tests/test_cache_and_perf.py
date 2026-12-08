"""Tests for shared async Redis/TTL cache and query optimizations."""

from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from app.core.cache import AsyncCache, cache


@pytest.mark.asyncio
async def test_async_cache_ttl_lru_and_delete():
    local_cache = AsyncCache(max_local_entries=2, use_redis=False)

    await local_cache.set_json("k1", {"v": 1}, ttl_seconds=60)
    await local_cache.set_json("k2", {"v": 2}, ttl_seconds=60)
    assert await local_cache.get_json("k1") == {"v": 1}

    # k2 is now least-recently-used; adding k3 evicts k2
    await local_cache.set_json("k3", {"v": 3}, ttl_seconds=60)
    assert await local_cache.get_json("k2") is None
    assert await local_cache.get_json("k1") == {"v": 1}
    assert await local_cache.get_json("k3") == {"v": 3}

    # Non-positive TTL expires immediately
    await local_cache.set_json("k1", {"v": 99}, ttl_seconds=0)
    assert await local_cache.get_json("k1") is None

    # delete removes key cleanly
    await local_cache.delete("k3")
    assert await local_cache.get_json("k3") is None


@pytest.mark.asyncio
async def test_async_cache_get_or_set_and_redis_fallback():
    local_cache = AsyncCache()
    calls = 0

    async def loader():
        nonlocal calls
        calls += 1
        return {"count": calls}

    first = await local_cache.get_or_set("org:stats:demo", 30, loader)
    second = await local_cache.get_or_set("org:stats:demo", 30, loader)
    assert first == {"count": 1}
    assert second == {"count": 1}
    assert calls == 1

    # Simulate Redis failure tripping circuit breaker to local fallback
    broken_redis = MagicMock()
    broken_redis.get = AsyncMock(side_effect=ConnectionError("Redis offline"))
    broken_redis.setex = AsyncMock(side_effect=ConnectionError("Redis offline"))

    with (
        patch.object(local_cache, "_should_use_redis", return_value=True),
        patch.object(local_cache, "_get_redis", return_value=broken_redis),
    ):
        await local_cache.set_json("fallback:key", {"ok": True}, ttl_seconds=30)

    # Circuit breaker fell back to local cache seamlessly
    assert await local_cache.get_json("fallback:key") == {"ok": True}


@pytest.mark.asyncio
async def test_org_plan_cache_hit_and_invalidation_on_policy_update(
    client, auth_headers
):
    cache.clear_local()

    r1 = await client.get("/org/plan", headers=auth_headers)
    assert r1.status_code == 200
    assert r1.json()["require_verified_domains"] is False

    # Second read hits cache
    r2 = await client.get("/org/plan", headers=auth_headers)
    assert r2.status_code == 200
    assert r2.json()["require_verified_domains"] is False

    # Mutating policy invalidates cached plan
    upd = await client.patch(
        "/org/policy",
        json={"require_verified_domains": True},
        headers=auth_headers,
    )
    assert upd.status_code == 200

    r3 = await client.get("/org/plan", headers=auth_headers)
    assert r3.status_code == 200
    assert r3.json()["require_verified_domains"] is True


@pytest.mark.asyncio
async def test_org_stats_and_scans_projection(client, auth_headers):
    cache.clear_local()

    stats_res = await client.get("/org/stats", headers=auth_headers)
    assert stats_res.status_code == 200
    assert "total_scans" in stats_res.json()
    assert "total_users" in stats_res.json()

    scans_res = await client.get("/scans?limit=10&offset=0", headers=auth_headers)
    assert scans_res.status_code == 200
    assert isinstance(scans_res.json(), list)


@pytest.mark.asyncio
async def test_email_report_config_shared_cache_and_validation(client, auth_headers):
    cache.clear_local()

    default_res = await client.get("/email-reports/config", headers=auth_headers)
    assert default_res.status_code == 200
    assert default_res.json() == {
        "recipients": [],
        "frequency": "weekly",
        "enabled": False,
        "format": "pdf",
    }

    bad_res = await client.post(
        "/email-reports/config",
        json={"recipients": ["not-an-email"], "frequency": "hourly"},
        headers=auth_headers,
    )
    assert bad_res.status_code == 422

    save_res = await client.post(
        "/email-reports/config",
        json={
            "recipients": ["SecOps@Example.com", "secops@example.com"],
            "frequency": "biweekly",
            "enabled": True,
            "format": "csv",
        },
        headers=auth_headers,
    )
    assert save_res.status_code == 200
    assert save_res.json() == {
        "recipients": ["secops@example.com"],
        "frequency": "biweekly",
        "enabled": True,
        "format": "csv",
    }

    get_res = await client.get("/email-reports/config", headers=auth_headers)
    assert get_res.status_code == 200
    assert get_res.json()["enabled"] is True
    assert get_res.json()["recipients"] == ["secops@example.com"]

    logs_res = await client.get(
        "/org/audit-logs?action=EMAIL_REPORT_CONFIG_UPDATED", headers=auth_headers
    )
    assert logs_res.status_code == 200
    assert len(logs_res.json()) >= 1


@pytest.mark.asyncio
async def test_public_repo_badge_caching(client):
    cache.clear_local()

    r1 = await client.get("/badge/repo/sagarpritam/SageAI.svg")
    assert r1.status_code == 200
    assert r1.headers["content-type"].startswith("image/svg+xml")
    assert "SageAI Security" in r1.text

    r2 = await client.get("/badge/repo/sagarpritam/SageAI.svg")
    assert r2.status_code == 200
    assert r2.text == r1.text
