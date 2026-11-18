import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.finance.trans_galactic_wealth_fund import TransGalacticWealthFundService

client = TestClient(app)


def test_trans_galactic_wealth_fund_service():
    service = TransGalacticWealthFundService()
    summary = service.get_fund_summary()
    assert summary["fund_id"] == "TGWF-RESERVE-SOV-01"
    assert summary["aum_quadrillion_usd"] >= 40.0
    assert summary["relativistic_arbitrage_yield_apy"] >= 10.0

    tranches = service.get_sovereign_tranches()
    assert len(tranches) >= 4

    receipt = service.rebalance_sovereign_tranche(
        target_tranche_id="TGWF-CORE-01",
        rebalance_capital_quadrillion_usd=1.5,
    )
    assert receipt["rebalance_id"].startswith("REB-TGWF-")
    assert receipt["status"] == "EXECUTED_CONFIRMED"
    assert receipt["rebalance_capital_quadrillion_usd"] == 1.5


def test_trans_galactic_wealth_fund_api_endpoints():
    res_sum = client.get("/api/finance/trans-galactic-wealth-fund/summary")
    assert res_sum.status_code == 200
    assert res_sum.json()["fund_id"] == "TGWF-RESERVE-SOV-01"

    res_tr = client.get("/api/finance/trans-galactic-wealth-fund/tranches")
    assert res_tr.status_code == 200
    assert len(res_tr.json()) >= 4

    res_reb = client.post(
        "/api/finance/trans-galactic-wealth-fund/rebalance",
        json={
            "target_tranche_id": "TGWF-CORE-01",
            "rebalance_capital_quadrillion_usd": 2.0,
        },
    )
    assert res_reb.status_code == 200
    data = res_reb.json()
    assert data["rebalance_id"].startswith("REB-TGWF-")
    assert data["status"] == "EXECUTED_CONFIRMED"
