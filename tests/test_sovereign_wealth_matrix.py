import pytest
from app.services.finance.sovereign_wealth_matrix import SovereignWealthMatrixService


@pytest.fixture
def swf_service():
    return SovereignWealthMatrixService()


def test_get_summary(swf_service):
    summary = swf_service.get_summary()
    assert summary["matrix_id"] == "swf-algorithmic-macro-rebalancer-01"
    assert summary["status"] == "SOVEREIGN_MACRO_ALLOCATION_OPTIMAL"
    assert summary["total_sovereign_aum_usd"] > 1e12
    assert summary["participating_funds"] >= 10
    assert summary["sharpe_ratio_composite"] > 2.0
    assert summary["maximum_market_impact_bps"] < 1.0


def test_list_allocations(swf_service):
    allocations = swf_service.list_allocations()
    assert isinstance(allocations, list)
    assert len(allocations) >= 4
    alloc_ids = [a["allocation_id"] for a in allocations]
    assert "swf-alloc-critical-minerals" in alloc_ids
    assert "swf-alloc-compute-infra" in alloc_ids


def test_rebalance_portfolio(swf_service):
    res = swf_service.rebalance_portfolio("swf-alloc-critical-minerals", rebalance_amount_usd=3800000000.0)
    assert res["success"] is True
    assert res["receipt_id"].startswith("SWF-REBAL-")
    assert res["allocation_id"] == "swf-alloc-critical-minerals"
    assert res["rebalance_amount_usd"] == 3800000000.0
    assert res["status"] == "SOVEREIGN_PORTFOLIO_BALANCED_OPTIMAL"
