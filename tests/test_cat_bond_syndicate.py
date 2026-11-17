import pytest
from app.services.finance.cat_bond_syndicate import CatBondSyndicateService

def test_cat_bond_summary():
    service = CatBondSyndicateService()
    summary = service.get_syndicate_summary()
    assert summary["syndicate_id"] == "cat-bond-reinsurance-mesh-01"
    assert summary["status"] == "PARAMETRIC_POOL_ACTIVE"
    assert summary["total_underwriting_capacity_usd"] >= 200000000.0
    assert summary["weighted_coupon_yield_pct"] > 5.0
    assert summary["loss_ratio_pct"] == 0.0

def test_cat_bonds():
    service = CatBondSyndicateService()
    bonds = service.get_bonds()
    assert len(bonds) >= 4
    b_ids = [b["bond_id"] for b in bonds]
    assert "cat-bond-subsea-cut" in b_ids
    assert "cat-bond-solar-flare" in b_ids
    assert all("ARMED" in b["status"] for b in bonds)

def test_trigger_parametric():
    service = CatBondSyndicateService()
    receipt = service.trigger_parametric_evaluation(bond_id="cat-bond-subsea-cut")
    assert receipt["success"] is True
    assert receipt["receipt_id"].startswith("CAT-ORACLE-PAY-")
    assert receipt["settlement_action"] == "ORACLE_VERIFIED_ARMED_NO_DRAWDOWN"
    assert receipt["status"] == "PARAMETRIC_ZERO_LOSS_PRESERVED"
