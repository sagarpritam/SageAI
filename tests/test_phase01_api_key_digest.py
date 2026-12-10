"""Regression tests for SHA-256 API key digest storage, expiry, and legacy upgrade."""

import json
import uuid
from datetime import datetime, timedelta, timezone

import pytest
from sqlalchemy import select

from app.core.security import (
    format_api_key_prefix,
    hash_api_key,
    verify_api_key_digest,
)
from app.models.api_key import APIKey
from app.models.user import User


async def _register_admin(client) -> tuple[str, dict[str, str]]:
    uid = uuid.uuid4().hex[:8]
    email = f"apikey_admin_{uid}@example.com"
    reg = await client.post(
        "/auth/register",
        json={
            "email": email,
            "password": "Password123!",
            "organization_name": f"ApiKeyOrg_{uid}",
        },
    )
    assert reg.status_code in (200, 201), reg.text
    login = await client.post(
        "/auth/login",
        json={"email": email, "password": "Password123!"},
    )
    assert login.status_code == 200, login.text
    token = login.json()["access_token"]
    return email, {"Authorization": f"Bearer {token}"}


def test_verify_api_key_digest_unit():
    digest = hash_api_key("sageai_unit_secret_value")
    assert digest.startswith("sha256$")
    assert verify_api_key_digest("sageai_unit_secret_value", digest) is True
    assert verify_api_key_digest("sageai_wrong_value", digest) is False
    assert verify_api_key_digest("sageai_legacy_raw", "sageai_legacy_raw") is True
    assert verify_api_key_digest("sageai_wrong_value", "sageai_legacy_raw") is False


@pytest.mark.asyncio
async def test_api_key_stored_as_sha256_digest_and_not_exposed_on_list(
    client, db_session
):
    _, headers = await _register_admin(client)

    res = await client.post(
        "/api-keys?name=digest-check&expires_in_days=30",
        headers=headers,
    )
    assert res.status_code == 200, res.text
    payload = res.json()
    raw_key = payload["key"]
    key_id = payload["id"]

    assert raw_key.startswith("sageai_")
    assert payload["key_prefix"] == format_api_key_prefix(raw_key)
    assert payload["expires_at"] is not None

    db_session.expire_all()
    row = (
        await db_session.execute(select(APIKey).where(APIKey.id == key_id))
    ).scalar_one()

    assert row.key != raw_key
    assert row.key.startswith("sha256$")
    assert row.key == hash_api_key(raw_key)
    assert row.key_prefix == format_api_key_prefix(raw_key)
    assert row.expires_at is not None

    list_res = await client.get("/api-keys", headers=headers)
    assert list_res.status_code == 200, list_res.text
    entries = list_res.json()
    match = next(item for item in entries if item["id"] == key_id)

    assert match["key_preview"] == format_api_key_prefix(raw_key)
    assert match["expires_at"] is not None
    assert "key" not in match

    serialized = json.dumps(entries)
    assert raw_key not in serialized
    assert row.key not in serialized


@pytest.mark.asyncio
async def test_api_key_auth_header_variants_and_digest_rejection(client, db_session):
    _, headers = await _register_admin(client)

    res = await client.post("/api-keys?name=header-variants", headers=headers)
    assert res.status_code == 200, res.text
    raw_key = res.json()["key"]
    key_id = res.json()["id"]

    db_session.expire_all()
    stored_digest = (
        await db_session.execute(select(APIKey.key).where(APIKey.id == key_id))
    ).scalar_one()

    r_x_api = await client.get("/org/plan", headers={"X-API-Key": raw_key})
    assert r_x_api.status_code == 200, r_x_api.text

    r_bearer = await client.get(
        "/org/plan", headers={"Authorization": f"Bearer {raw_key}"}
    )
    assert r_bearer.status_code == 200, r_bearer.text

    r_digest_header = await client.get(
        "/org/plan", headers={"X-API-Key": stored_digest}
    )
    assert r_digest_header.status_code == 401

    r_digest_bearer = await client.get(
        "/org/plan", headers={"Authorization": f"Bearer {stored_digest}"}
    )
    assert r_digest_bearer.status_code == 401

    r_wrong = await client.get(
        "/org/plan", headers={"X-API-Key": "sageai_nonexistent_secret"}
    )
    assert r_wrong.status_code == 401


@pytest.mark.asyncio
async def test_api_key_expiry_and_revocation_return_401(client, db_session):
    _, headers = await _register_admin(client)

    exp_res = await client.post(
        "/api-keys?name=expiring-key&expires_in_days=7",
        headers=headers,
    )
    assert exp_res.status_code == 200, exp_res.text
    exp_raw = exp_res.json()["key"]
    exp_id = exp_res.json()["id"]

    ok_res = await client.get("/org/plan", headers={"X-API-Key": exp_raw})
    assert ok_res.status_code == 200

    row = (
        await db_session.execute(select(APIKey).where(APIKey.id == exp_id))
    ).scalar_one()
    row.expires_at = datetime.now(timezone.utc) - timedelta(minutes=5)
    await db_session.commit()

    expired_x = await client.get("/org/plan", headers={"X-API-Key": exp_raw})
    assert expired_x.status_code == 401

    expired_b = await client.get(
        "/org/plan", headers={"Authorization": f"Bearer {exp_raw}"}
    )
    assert expired_b.status_code == 401

    rev_res = await client.post("/api-keys?name=revoke-me", headers=headers)
    assert rev_res.status_code == 200, rev_res.text
    rev_raw = rev_res.json()["key"]
    rev_id = rev_res.json()["id"]

    assert (
        await client.get("/org/plan", headers={"X-API-Key": rev_raw})
    ).status_code == 200

    del_res = await client.delete(f"/api-keys/{rev_id}", headers=headers)
    assert del_res.status_code == 200, del_res.text

    revoked_check = await client.get("/org/plan", headers={"X-API-Key": rev_raw})
    assert revoked_check.status_code == 401


@pytest.mark.asyncio
async def test_legacy_plaintext_api_key_auto_upgrades_to_digest(client, db_session):
    email, _ = await _register_admin(client)

    db_session.expire_all()
    user = (
        await db_session.execute(select(User).where(User.email == email))
    ).scalar_one()

    legacy_raw = f"sageai_legacy_{uuid.uuid4().hex}"
    legacy_row = APIKey(
        key=legacy_raw,
        name="legacy-unhashed",
        organization_id=user.organization_id,
        created_by=user.id,
        is_active=True,
    )
    db_session.add(legacy_row)
    await db_session.commit()
    await db_session.refresh(legacy_row)
    legacy_id = legacy_row.id

    first_auth = await client.get("/org/plan", headers={"X-API-Key": legacy_raw})
    assert first_auth.status_code == 200, first_auth.text

    db_session.expire_all()
    upgraded = (
        await db_session.execute(select(APIKey).where(APIKey.id == legacy_id))
    ).scalar_one()
    assert upgraded.key == hash_api_key(legacy_raw)
    assert upgraded.key.startswith("sha256$")
    assert upgraded.key_prefix == format_api_key_prefix(legacy_raw)

    second_auth = await client.get("/org/plan", headers={"X-API-Key": legacy_raw})
    assert second_auth.status_code == 200, second_auth.text
