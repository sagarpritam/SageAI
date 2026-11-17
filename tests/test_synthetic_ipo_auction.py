import pytest
from app.services.finance.synthetic_ipo_auction import SyntheticIpoAuctionService

def test_synthetic_ipo_market_summary():
    service = SyntheticIpoAuctionService()
    summary = service.get_market_summary()
    assert summary["venue_id"] == "venue-synthetic-ipo-dutch-01"
    assert summary["ticker_symbol"] == "SAGE"
    assert summary["implied_market_cap_usd"] >= 1000000000.0
    assert summary["clearing_price_usd"] > 0
    assert summary["oversubscription_ratio"] >= 1.0

def test_synthetic_ipo_bids():
    service = SyntheticIpoAuctionService()
    bids = service.get_bids()
    assert len(bids) >= 4
    bidder_names = [b["bidder_name"] for b in bids]
    assert any("Fidelity" in name for name in bidder_names)
    assert any("BlackRock" in name for name in bidder_names)

def test_synthetic_ipo_clear_auction():
    service = SyntheticIpoAuctionService()
    receipt = service.clear_dutch_auction(clearing_price=34.50)
    assert receipt["success"] is True
    assert receipt["clearing_price_usd"] == 34.50
    assert receipt["shares_distributed"] > 0
    assert receipt["merkle_root"].startswith("0x")
    assert receipt["status"] == "CLEARING_FINALIZED_DTCC_LOCKED"
