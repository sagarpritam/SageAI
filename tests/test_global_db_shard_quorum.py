"""Tests for Sub-Millisecond Global DB Cross-Region Shard Quorum & Chaos Evacuation Engine."""

import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app
from app.services.infrastructure.global_db_shard_quorum import global_db_shard_service


@pytest.mark.asyncio
async def test_get_db_nodes():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        res = await client.get("/api/infrastructure/db-quorum/nodes")
        assert res.status_code == 200
        nodes = res.json()
        assert len(nodes) == 5
        assert any(n["provider"] == "Google Cloud Spanner" for n in nodes)
        assert any(n["provider"] == "AWS Aurora Global" for n in nodes)


@pytest.mark.asyncio
async def test_get_db_metrics():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        res = await client.get("/api/infrastructure/db-quorum/metrics")
        assert res.status_code == 200
        metrics = res.json()
        assert metrics["total_db_nodes"] == 5
        assert metrics["rpo_seconds"] == 0.0
        assert metrics["rto_failover_sla_ms"] == 12.0
        assert "HEALTHY" in metrics["raft_quorum_status"]


@pytest.mark.asyncio
async def test_evacuate_region():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        res = await client.post(
            "/api/infrastructure/db-quorum/evacuate",
            json={"region": "us-east-1", "reason": "CHAOS_BROWNOUT_TEST"},
        )
        assert res.status_code == 200
        data = res.json()
        assert data["status"] == "SUCCESS"
        receipt = data["receipt"]
        assert receipt["promoted_leader"] == "db-node-gcp-uscent1"
        assert receipt["failover_duration_ms"] < 12.0
        assert receipt["status"] == "CHAOS_FAILOVER_ACCOMPLISHED"
        assert "worm_merkle_seal" in receipt
