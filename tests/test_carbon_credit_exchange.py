import pytest
from app.services.finance.carbon_credit_exchange import CarbonCreditExchangeService

def test_carbon_pool_summary():
    service = CarbonCreditExchangeService()
    summary = service.get_pool_summary()
    assert summary["exchange_id"] == "carbon-arbitrage-pool-paris-01"
    assert summary["status"] == "SOVEREIGN_REGISTRY_LINKED_ACTIVE"
    assert summary["total_credit_pool_tco2e"] >= 100000
    assert summary["datacenter_power_offset_ratio_pct"] == 100.0
    assert summary["dual_counting_prevention_guarantee"] is True

def test_carbon_tranches():
    service = CarbonCreditExchangeService()
    tranches = service.get_credit_tranches()
    assert len(tranches) >= 4
    t_ids = [t["tranche_id"] for t in tranches]
    assert "carb-tranche-nordic-hydro" in t_ids
    assert "carb-tranche-amazon-redd" in t_ids
    assert all(t["status"] == "SOVEREIGN_RETIREMENT_READY" for t in tranches)

def test_retire_carbon_credits():
    service = CarbonCreditExchangeService()
    receipt = service.retire_carbon_credits(tranche_id="carb-tranche-nordic-hydro", tons=1000)
    assert receipt["success"] is True
    assert receipt["receipt_id"].startswith("CARB-RETIRE-")
    assert receipt["tons_retired"] == 1000
    assert receipt["unfccc_retirement_serial"].startswith("A6-SAGE-")
    assert receipt["status"] == "RETIRED_ON_CHAIN_IMMUTABLE"
