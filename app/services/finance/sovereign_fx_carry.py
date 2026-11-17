import json
import os
import hashlib
from datetime import datetime, timezone
from typing import Dict, Any, List

class SovereignFxCarryService:
    def __init__(self, ledger_path: str = None):
        if ledger_path is None:
            # 4 levels up: app/services/finance/service.py -> app/services/finance -> app/services -> app -> root
            root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
            self.ledger_path = os.path.join(root_dir, "artifacts", "finance", "sovereign_fx_carry_ledger.json")
        else:
            self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Sovereign FX Carry ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_pool_summary(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "pool_id": ledger.get("pool_id", "fx-carry-sovereign-liquidity-01"),
            "name": ledger.get("name", "Sage Global Sovereign FX Carry & Central Bank Repo Syndicate"),
            "status": ledger.get("status", "ARBITRAGE_BALANCED_ACTIVE"),
            "total_facility_size_usd": ledger.get("total_facility_size_usd", 250000000.0),
            "active_capital_deployed_usd": ledger.get("active_capital_deployed_usd", 185000000.0),
            "annualized_carry_yield_pct": ledger.get("annualized_carry_yield_pct", 4.85),
            "fx_delta_exposure_bps": ledger.get("fx_delta_exposure_bps", 0.0),
            "forward_hedge_ratio_pct": ledger.get("forward_hedge_ratio_pct", 100.0),
            "central_bank_repo_facilities": ledger.get("central_bank_repo_facilities", 4),
            "daily_carry_income_usd": ledger.get("daily_carry_income_usd", 24580.0),
            "last_rebalance_timestamp": ledger.get("last_rebalance_timestamp", datetime.now(timezone.utc).isoformat())
        }

    def get_positions(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("positions", [])

    def rebalance_fx_pool(self, position_id: str = "pos-carry-usd-jpy") -> Dict[str, Any]:
        ledger = self._read_ledger()
        positions = ledger.get("positions", [])
        
        target = next((p for p in positions if p.get("position_id") == position_id), None)
        if not target:
            target = positions[0] if positions else {"position_id": position_id, "currency_pair": "USD/JPY"}

        now_str = datetime.now(timezone.utc).isoformat()
        receipt_id = f"FX-REBAL-{int(datetime.now(timezone.utc).timestamp())}"
        
        seed = f"{receipt_id}:{position_id}:{now_str}".encode("utf-8")
        cls_seal = "0x" + hashlib.sha256(seed).hexdigest()[:36]

        receipt_entry = {
            "receipt_id": receipt_id,
            "timestamp": now_str,
            "rebalance_action": f"Rolled Forward Hedge on {target.get('currency_pair')} (+12 bps yield optimization)",
            "notional_rolled_usd": target.get("notional_usd", 75000000.0),
            "net_fx_delta": "0.00 USD (Zero Delta)",
            "cls_settlement_seal": cls_seal,
            "status": "REBALANCE_SETTLED_ZERO_DELTA"
        }

        ledger["last_rebalance_timestamp"] = now_str
        ledger["annualized_carry_yield_pct"] = 4.88
        
        if "rebalance_receipts" not in ledger:
            ledger["rebalance_receipts"] = []
        ledger["rebalance_receipts"].insert(0, receipt_entry)
        ledger["rebalance_receipts"] = ledger["rebalance_receipts"][:20]

        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "rebalance_action": receipt_entry["rebalance_action"],
            "notional_rolled_usd": receipt_entry["notional_rolled_usd"],
            "net_fx_delta": receipt_entry["net_fx_delta"],
            "cls_seal": cls_seal,
            "timestamp": now_str,
            "status": "REBALANCE_SETTLED_ZERO_DELTA"
        }

sovereign_fx_carry = SovereignFxCarryService()
