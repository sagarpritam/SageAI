"""
Tests for Automated Secondary Liquidity, 409A Valuation & ESOP Cap Table Portal.
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.finance.esop_secondary_liquidity import esop_liquidity_engine


@pytest.fixture
def client():
    return TestClient(app)


def test_esop_liquidity_engine_list_and_metrics():
    grants = esop_liquidity_engine.list_grants()
    assert len(grants) == 5
    employees = [g["employee_name"] for g in grants]
    assert "Elena Rostova" in employees
    assert "Marcus Vance" in employees

    metrics = esop_liquidity_engine.get_metrics()
    assert metrics["post_money_valuation_usd"] == 48000000
    assert metrics["series_a_preferred_price_usd"] == 6.00
    assert metrics["common_stock_409a_fmv_usd"] == 2.85


def test_esop_liquidity_engine_exercise():
    res = esop_liquidity_engine.execute_tender_exercise("GRANT-001", 18000)
    assert res["status"] == "SUCCESS"
    receipt = res["receipt"]
    assert receipt["grant_id"] == "GRANT-001"
    assert receipt["shares_tendered"] == 18000
    assert receipt["preferred_share_price_usd"] == 6.00
    assert receipt["status"] == "SECONDARY_LIQUIDITY_DISBURSED"


def test_esop_liquidity_api_endpoints(client):
    grants_resp = client.get("/api/finance/esop-liquidity/grants")
    assert grants_resp.status_code == 200
    assert len(grants_resp.json()) == 5

    met_resp = client.get("/api/finance/esop-liquidity/metrics")
    assert met_resp.status_code == 200
    assert met_resp.json()["board_ratification_status"] == "UNANIMOUS_BOARD_CONSENT_SEALED"

    ex_resp = client.post("/api/finance/esop-liquidity/exercise", json={"grant_id": "GRANT-002"})
    assert ex_resp.status_code == 200
    assert ex_resp.json()["status"] == "SUCCESS"
