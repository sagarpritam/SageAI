"""Organization, API keys, and webhook endpoint tests."""

import pytest


@pytest.mark.asyncio
async def test_get_plan(client, auth_headers):
    r = await client.get("/org/plan", headers=auth_headers)
    assert r.status_code == 200
    assert "plan" in r.json()


@pytest.mark.asyncio
async def test_list_plans(client, auth_headers):
    r = await client.get("/org/plans", headers=auth_headers)
    assert r.status_code == 200
    plans = r.json()
    assert "free" in plans
    assert "pro" in plans


@pytest.mark.asyncio
async def test_get_org_stats(client, auth_headers):
    r = await client.get("/org/stats", headers=auth_headers)
    assert r.status_code == 200
    data = r.json()
    assert "total_scans" in data
    assert "total_users" in data


@pytest.mark.asyncio
async def test_list_org_users(client, auth_headers):
    r = await client.get("/org/users", headers=auth_headers)
    assert r.status_code == 200
    assert isinstance(r.json(), list)


@pytest.mark.asyncio
async def test_create_api_key(client, auth_headers):
    r = await client.post("/api-keys?name=test-key", headers=auth_headers)
    assert r.status_code == 200
    data = r.json()
    assert "key" in data
    assert data["key"].startswith("sageai_")


@pytest.mark.asyncio
async def test_list_api_keys(client, auth_headers):
    await client.post("/api-keys?name=list-key", headers=auth_headers)
    r = await client.get("/api-keys", headers=auth_headers)
    assert r.status_code == 200
    assert len(r.json()) >= 1


@pytest.mark.asyncio
async def test_create_webhook(client, auth_headers):
    r = await client.post(
        "/webhooks?url=https://example.com/hook&event=scan.completed",
        headers=auth_headers,
    )
    assert r.status_code == 200
    assert r.json()["event"] == "scan.completed"


@pytest.mark.asyncio
async def test_list_webhooks(client, auth_headers):
    await client.post(
        "/webhooks?url=https://example.com/hook2&event=scan.completed",
        headers=auth_headers,
    )
    r = await client.get("/webhooks", headers=auth_headers)
    assert r.status_code == 200
    assert len(r.json()) >= 1


@pytest.mark.asyncio
async def test_webhook_test_fire_and_error_handling(client, auth_headers):
    from unittest.mock import AsyncMock, patch

    create_res = await client.post(
        "/webhooks?url=https://example.com/hook-test&event=scan.completed",
        headers=auth_headers,
    )
    assert create_res.status_code == 200
    webhook_id = create_res.json()["id"]

    with patch(
        "app.routers.webhook_routes.deliver_single_webhook",
        new=AsyncMock(return_value=(True, "")),
    ):
        ok_res = await client.post(f"/webhooks/{webhook_id}/test", headers=auth_headers)
    assert ok_res.status_code == 200
    assert ok_res.json()["status"] == "delivered"

    with patch(
        "app.routers.webhook_routes.deliver_single_webhook",
        new=AsyncMock(return_value=(False, "HTTP 500")),
    ):
        fail_res = await client.post(
            f"/webhooks/{webhook_id}/test", headers=auth_headers
        )
    assert fail_res.status_code == 502
    assert "HTTP 500" in fail_res.json()["detail"]

    missing_res = await client.post(
        "/webhooks/nonexistent-hook-id/test", headers=auth_headers
    )
    assert missing_res.status_code == 404


@pytest.mark.asyncio
async def test_org_update_user_role_reviewer_and_lead(client, auth_headers):
    users_res = await client.get("/org/users", headers=auth_headers)
    assert users_res.status_code == 200
    user_id = users_res.json()[0]["id"]

    for target_role in ("reviewer", "lead", "admin"):
        upd = await client.patch(
            f"/org/users/{user_id}/role?role={target_role}", headers=auth_headers
        )
        assert upd.status_code == 200
        assert target_role in upd.json()["message"]

    bad = await client.patch(
        f"/org/users/{user_id}/role?role=superuser", headers=auth_headers
    )
    assert bad.status_code == 400


@pytest.mark.asyncio
async def test_security_headers(client):
    r = await client.get("/")
    assert r.headers.get("x-frame-options") == "DENY"
    assert r.headers.get("x-content-type-options") == "nosniff"
    assert "max-age" in r.headers.get("strict-transport-security", "")
