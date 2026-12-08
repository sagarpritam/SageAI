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


@pytest.mark.asyncio
async def test_org_invite_create_accept_and_revoke(client, auth_headers):
    # Create invite for reviewer
    create_res = await client.post(
        "/org/invites",
        json={"email": "Reviewer.New@example.com", "role": "reviewer"},
        headers=auth_headers,
    )
    assert create_res.status_code == 201
    inv_data = create_res.json()
    assert inv_data["email"] == "reviewer.new@example.com"
    assert inv_data["role"] == "reviewer"
    assert inv_data["status"] == "pending"
    assert inv_data["invite_token"].startswith("sageinv_")

    # Duplicate pending invite is rejected with 409
    dup_res = await client.post(
        "/org/invites",
        json={"email": "reviewer.new@example.com", "role": "member"},
        headers=auth_headers,
    )
    assert dup_res.status_code == 409

    # Free plan max_users=2 (1 existing admin + 1 pending invite = 2) blocks a 3rd seat
    limit_res = await client.post(
        "/org/invites",
        json={"email": "third.seat@example.com", "role": "member"},
        headers=auth_headers,
    )
    assert limit_res.status_code == 403

    # List invites shows the pending invite
    list_res = await client.get("/org/invites", headers=auth_headers)
    assert list_res.status_code == 200
    assert any(
        i["id"] == inv_data["id"] and i["status"] == "pending" for i in list_res.json()
    )

    # Accept the invite
    accept_res = await client.post(
        "/org/invites/accept",
        json={"token": inv_data["invite_token"], "password": "Str0ng!InvitePassword"},
    )
    assert accept_res.status_code == 201
    tokens = accept_res.json()
    assert "access_token" in tokens
    assert "refresh_token" in tokens

    # Re-accepting the same invite fails
    reuse_res = await client.post(
        "/org/invites/accept",
        json={"token": inv_data["invite_token"], "password": "Str0ng!InvitePassword"},
    )
    assert reuse_res.status_code == 400

    # New user appears in /org/users with assigned role
    users_res = await client.get("/org/users", headers=auth_headers)
    assert users_res.status_code == 200
    assert any(
        u["email"] == "reviewer.new@example.com" and u["role"] == "reviewer"
        for u in users_res.json()
    )


@pytest.mark.asyncio
async def test_org_invite_revoke(client, auth_headers):
    create_res = await client.post(
        "/org/invites",
        json={"email": "revoke.target@example.com", "role": "lead"},
        headers=auth_headers,
    )
    assert create_res.status_code == 201
    inv = create_res.json()

    del_res = await client.delete(f"/org/invites/{inv['id']}", headers=auth_headers)
    assert del_res.status_code == 200
    assert del_res.json()["status"] == "revoked"

    accept_revoked = await client.post(
        "/org/invites/accept",
        json={"token": inv["invite_token"], "password": "Str0ng!InvitePassword"},
    )
    assert accept_revoked.status_code == 400


@pytest.mark.asyncio
async def test_org_audit_logs_enrichment_and_filtering(client, auth_headers):
    # Trigger a policy update + invite creation to generate audit logs
    policy_res = await client.patch(
        "/org/policy",
        json={"require_verified_domains": True},
        headers=auth_headers,
    )
    assert policy_res.status_code == 200

    inv_res = await client.post(
        "/org/invites",
        json={"email": "audit.check@example.com", "role": "member"},
        headers=auth_headers,
    )
    assert inv_res.status_code == 201

    all_logs = await client.get(
        "/org/audit-logs?limit=10&offset=0", headers=auth_headers
    )
    assert all_logs.status_code == 200
    entries = all_logs.json()
    assert len(entries) >= 2
    assert any(e.get("actor_email") for e in entries)

    filtered = await client.get(
        "/org/audit-logs?action=org_policy_updated",
        headers=auth_headers,
    )
    assert filtered.status_code == 200
    filtered_entries = filtered.json()
    assert len(filtered_entries) >= 1
    assert all(e["action"] == "ORG_POLICY_UPDATED" for e in filtered_entries)


@pytest.mark.asyncio
async def test_api_key_emits_audit_events(client, auth_headers):
    create_res = await client.post("/api-keys?name=audit-cli-key", headers=auth_headers)
    assert create_res.status_code == 200
    key_id = create_res.json()["id"]

    del_res = await client.delete(f"/api-keys/{key_id}", headers=auth_headers)
    assert del_res.status_code == 200

    logs_res = await client.get("/org/audit-logs?limit=20", headers=auth_headers)
    assert logs_res.status_code == 200
    actions = {entry["action"] for entry in logs_res.json()}
    assert "API_KEY_CREATED" in actions
    assert "API_KEY_REVOKED" in actions
