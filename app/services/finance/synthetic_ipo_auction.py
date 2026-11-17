import json
import os
import hashlib
from datetime import datetime, timezone
from typing import Dict, Any, List

class SyntheticIpoAuctionService:
    def __init__(self, ledger_path: str = None):
        if ledger_path is None:
            # 4 levels up: app/services/finance/service.py -> app/services/finance -> app/services -> app -> root
            root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
            self.ledger_path = os.path.join(root_dir, "artifacts", "finance", "synthetic_ipo_ledger.json")
        else:
            self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Synthetic IPO ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_market_summary(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "venue_id": ledger.get("venue_id", "venue-synthetic-ipo-dutch-01"),
            "name": ledger.get("name", "Sage Direct Listing & Dutch Auction Settlement Facility"),
            "status": ledger.get("status", "AUCTION_PRICED_OVERSUBSCRIBED"),
            "ticker_symbol": ledger.get("ticker_symbol", "SAGE"),
            "exchange_target": ledger.get("exchange_target", "NASDAQ Global Select Market"),
            "implied_market_cap_usd": ledger.get("implied_market_cap_usd", 1200000000.0),
            "shares_offered_count": ledger.get("shares_offered_count", 4347826),
            "clearing_price_usd": ledger.get("clearing_price_usd", 34.50),
            "total_bids_submitted_count": ledger.get("total_bids_submitted_count", 86),
            "total_demand_shares": ledger.get("total_demand_shares", 10869565),
            "oversubscription_ratio": ledger.get("oversubscription_ratio", 2.50),
            "greenshoe_overallotment_shares": ledger.get("greenshoe_overallotment_shares", 652174),
            "greenshoe_stabilization_active": ledger.get("greenshoe_stabilization_active", True),
            "gross_proceeds_usd": ledger.get("gross_proceeds_usd", 150000000.0),
            "last_clearing_timestamp": ledger.get("last_clearing_timestamp", datetime.now(timezone.utc).isoformat())
        }

    def get_bids(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("order_book", [])

    def clear_dutch_auction(self, clearing_price: float = 34.50) -> Dict[str, Any]:
        ledger = self._read_ledger()
        now_str = datetime.now(timezone.utc).isoformat()
        receipt_id = f"IPO-SETTLE-{int(datetime.now(timezone.utc).timestamp())}"
        
        shares_distributed = ledger.get("shares_offered_count", 4347826)
        gross_capital = round(shares_distributed * clearing_price, 2)
        merkle_root = "0x" + hashlib.sha256(f"{receipt_id}:{clearing_price}:{gross_capital}:{now_str}".encode("utf-8")).hexdigest()[:40]

        receipt_entry = {
            "receipt_id": receipt_id,
            "timestamp": now_str,
            "clearing_price_usd": clearing_price,
            "total_shares_distributed": shares_distributed,
            "gross_capital_raised_usd": gross_capital,
            "dtcc_fast_eligible": True,
            "merkle_distribution_root": merkle_root,
            "status": "CLEARING_FINALIZED_DTCC_LOCKED"
        }

        ledger["last_clearing_timestamp"] = now_str
        ledger["clearing_price_usd"] = clearing_price
        ledger["gross_proceeds_usd"] = gross_capital
        ledger["status"] = "AUCTION_FINALIZED_AND_SETTLED"
        
        if "settlement_receipts" not in ledger:
            ledger["settlement_receipts"] = []
        ledger["settlement_receipts"].insert(0, receipt_entry)
        ledger["settlement_receipts"] = ledger["settlement_receipts"][:20]

        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "clearing_price_usd": clearing_price,
            "shares_distributed": shares_distributed,
            "gross_capital_raised_usd": gross_capital,
            "merkle_root": merkle_root,
            "timestamp": now_str,
            "status": "CLEARING_FINALIZED_DTCC_LOCKED"
        }

synthetic_ipo_auction = SyntheticIpoAuctionService()
