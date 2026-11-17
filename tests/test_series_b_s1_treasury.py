"""Tests for Series B Growth Engine, SEC Form S-1 Draft Generator & FX Treasury Portal."""

import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app
from app.services.finance.series_b_s1_treasury import series_b_s1_service


@pytest.mark.asyncio
async def test_get_series_b_overview():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        res = await client.get("/api/finance/series-b-s1/overview")
        assert res.status_code == 200
        overview = res.json()
        assert overview["current_arr_usd"] == 14800000
        assert overview["net_revenue_retention_pct"] == 142.0
        assert overview["series_b_post_money_valuation_usd"] == 120000000
        assert overview["rule_of_40_score"] == 58.0


@pytest.mark.asyncio
async def test_get_series_b_treasury():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        res = await client.get("/api/finance/series-b-s1/treasury")
        assert res.status_code == 200
        treasury = res.json()
        assert treasury["total_reserves_usd_equivalent"] == 14200000
        assert len(treasury["accounts"]) == 4
        assert any(acc["currency"] == "EUR" for acc in treasury["accounts"])
        assert any(acc["currency"] == "USD" for acc in treasury["accounts"])


@pytest.mark.asyncio
async def test_generate_s1_prospectus():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        res = await client.post(
            "/api/finance/series-b-s1/generate-prospectus",
            json={"filing_entity": "SageAI, Inc."},
        )
        assert res.status_code == 200
        data = res.json()
        assert data["status"] == "SUCCESS"
        receipt = data["receipt"]
        assert receipt["filing_entity"] == "SageAI, Inc."
        assert receipt["status"] == "REGISTRATION_DRAFT_SEALED"
        assert receipt["sections_compiled"] == 5
        assert "EDGAR-" in receipt["edgar_submission_seal"]
