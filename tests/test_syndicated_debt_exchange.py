import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.finance.syndicated_debt_exchange import SyndicatedDebtExchangeService

client = TestClient(app)


def test_syndicated_debt_exchange_service():
    service = SyndicatedDebtExchangeService()
    summary = service.get_exchange_summary()
    assert summary["exchange_id"] == "CSDE-KARDASHEV-MULTI-01"
    assert summary["total_syndicated_debt_quadrillion_usd"] >= 100.0
    assert summary["dark_energy_collateral_ratio"] >= 2.0

    facilities = service.get_debt_facilities()
    assert len(facilities) >= 4

    receipt = service.issue_syndicated_debt(
        facility_id="CSDE-VIRGO-01",
        syndicated_capital_quadrillion_usd=3.0,
    )
    assert receipt["issuance_id"].startswith("ISS-CSDE-")
    assert receipt["status"] == "AUCTION_CLEARED_SETTLED"
    assert receipt["syndicated_capital_quadrillion_usd"] == 3.0


def test_syndicated_debt_exchange_api_endpoints():
    res_sum = client.get("/api/finance/syndicated-debt-exchange/summary")
    assert res_sum.status_code == 200
    assert res_sum.json()["exchange_id"] == "CSDE-KARDASHEV-MULTI-01"

    res_fac = client.get("/api/finance/syndicated-debt-exchange/facilities")
    assert res_fac.status_code == 200
    assert len(res_fac.json()) >= 4

    res_iss = client.post(
        "/api/finance/syndicated-debt-exchange/issue",
        json={
            "facility_id": "CSDE-VIRGO-01",
            "syndicated_capital_quadrillion_usd": 2.0,
        },
    )
    assert res_iss.status_code == 200
    data = res_iss.json()
    assert data["issuance_id"].startswith("ISS-CSDE-")
    assert data["status"] == "AUCTION_CLEARED_SETTLED"
