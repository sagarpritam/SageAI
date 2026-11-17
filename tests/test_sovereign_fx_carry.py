import pytest
from app.services.finance.sovereign_fx_carry import SovereignFxCarryService

def test_sovereign_fx_pool_summary():
    service = SovereignFxCarryService()
    summary = service.get_pool_summary()
    assert summary["pool_id"] == "fx-carry-sovereign-liquidity-01"
    assert summary["status"] == "ARBITRAGE_BALANCED_ACTIVE"
    assert summary["total_facility_size_usd"] >= 100000000.0
    assert summary["annualized_carry_yield_pct"] > 4.0
    assert summary["fx_delta_exposure_bps"] == 0.0

def test_sovereign_fx_positions():
    service = SovereignFxCarryService()
    positions = service.get_positions()
    assert len(positions) >= 4
    p_ids = [p["position_id"] for p in positions]
    assert "pos-carry-usd-jpy" in p_ids
    assert all("ACTIVE" in p["status"] for p in positions)

def test_sovereign_fx_rebalance():
    service = SovereignFxCarryService()
    receipt = service.rebalance_fx_pool(position_id="pos-carry-usd-jpy")
    assert receipt["success"] is True
    assert receipt["receipt_id"].startswith("FX-REBAL-")
    assert receipt["notional_rolled_usd"] > 0
    assert receipt["cls_seal"].startswith("0x")
    assert receipt["status"] == "REBALANCE_SETTLED_ZERO_DELTA"
