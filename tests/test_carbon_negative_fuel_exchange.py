import pytest
from app.services.finance.carbon_negative_fuel_exchange import CarbonNegativeFuelExchangeService


@pytest.fixture
def fuel_service():
    return CarbonNegativeFuelExchangeService()


def test_get_summary(fuel_service):
    summary = fuel_service.get_summary()
    assert summary["exchange_id"] == "dac-synfuel-energy-clearing-01"
    assert summary["status"] == "SYNTHETIC_COMMODITY_CLEARING_ACTIVE"
    assert summary["total_co2_sequestered_metric_tons"] > 1000000.0
    assert summary["daily_synfuel_production_barrels"] >= 30000.0
    assert summary["lifecycle_carbon_intensity_gco2e_per_mj"] < 0.0  # Certified carbon-negative!
    assert summary["fischer_tropsch_catalytic_efficiency_pct"] > 85.0


def test_list_refineries(fuel_service):
    refineries = fuel_service.list_refineries()
    assert isinstance(refineries, list)
    assert len(refineries) >= 4
    refinery_ids = [r["refinery_id"] for r in refineries]
    assert "dac-refinery-reykjavik" in refinery_ids
    assert "dac-refinery-neom" in refinery_ids


def test_settle_contract(fuel_service):
    res = fuel_service.settle_contract("dac-refinery-reykjavik", barrels=5000.0)
    assert res["success"] is True
    assert res["contract_id"].startswith("SYNFUEL-TX-")
    assert res["refinery_id"] == "dac-refinery-reykjavik"
    assert res["fuel_barrels_settled"] == 5000.0
    assert res["status"] == "DAC_SYNFUEL_DELIVERY_CLEARED"
