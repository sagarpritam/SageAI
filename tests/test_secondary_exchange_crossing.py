import pytest
from app.services.finance.institutional_ats_crossing import InstitutionalAtsCrossingService

def test_secondary_exchange_market_summary():
    service = InstitutionalAtsCrossingService()
    summary = service.get_market_summary()
    assert summary["ats_venue_id"] == "ats-sage-darkpool-01"
    assert summary["status"] == "ACTIVE"
    assert summary["sec_crd_number"] == "318492"
    assert summary["crossing_spread_bps"] == 0.0
    assert summary["total_notional_volume_crossed_usd"] > 0

def test_secondary_exchange_order_book():
    service = InstitutionalAtsCrossingService()
    orders = service.get_order_book()
    assert len(orders) >= 4
    sides = [o["side"] for o in orders]
    assert "BUY" in sides
    assert "SELL" in sides

def test_secondary_exchange_cross_auction():
    service = InstitutionalAtsCrossingService()
    receipt = service.execute_cross_auction(target_midpoint_price=31.25)
    assert receipt["success"] is True
    assert receipt["shares_cleared"] > 0
    assert receipt["gross_notional_usd"] > 0
    assert receipt["merkle_root"].startswith("0x")
    assert receipt["settlement_status"] == "INSTANT_SETTLED_MERKLE_LOCKED"
