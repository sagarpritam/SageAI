import pytest
from app.services.finance.sovereign_lunar_ice_syndicate_clearing import SovereignLunarIceSyndicateService


@pytest.fixture
def lunar_ice_service(tmp_path):
    test_ledger = tmp_path / "test_lunar_ice_ledger.json"
    return SovereignLunarIceSyndicateService(ledger_path=str(test_ledger))


def test_lunar_ice_summary_initialization(lunar_ice_service):
    summary = lunar_ice_service.get_summary()
    assert summary["syndicate_id"] == "lunar-ice-hydration-clearing-01"
    assert summary["status"] == "POLAR_VOLATILE_CUSTODY_ACTIVE"
    assert summary["total_extracted_polar_ice_metric_tons"] >= 50000.0
    assert summary["syndicate_valuation_usd"] >= 4000000000.0
    assert summary["ice_purity_pct"] >= 99.0


def test_lunar_ice_reserves_listing(lunar_ice_service):
    reserves = lunar_ice_service.list_reserves()
    assert isinstance(reserves, list)


def test_settle_hydration_forward(lunar_ice_service):
    res = lunar_ice_service.settle_hydration_forward(
        reserve_id="lunar-ice-res-shackleton-01",
        settlement_usd=45000000.0,
        water_ice_tons=750.0,
    )
    assert res["success"] is True
    assert res["status"] == "LUNAR_HYDRATION_FORWARD_SETTLED"
    assert "LUNAR-ICE-CLR-" in res["receipt_id"]
    assert res["settlement_usd"] == 45000000.0
    assert res["water_ice_metric_tons_allocated"] == 750.0
    assert res["equivalent_lh2_tons"] > 0
