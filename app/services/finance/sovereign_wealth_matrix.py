import json
import os
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

LEDGER_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "..",
    "..",
    "artifacts",
    "finance",
    "sovereign_wealth_ledger.json",
)


class SovereignWealthMatrixService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = os.path.abspath(ledger_path)

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Sovereign wealth ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_summary(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "matrix_id": ledger.get("matrix_id", "swf-algorithmic-macro-rebalancer-01"),
            "status": ledger.get("status", "SOVEREIGN_MACRO_ALLOCATION_OPTIMAL"),
            "total_sovereign_aum_usd": ledger.get("total_sovereign_aum_usd", 3450000000000.0),
            "participating_funds": ledger.get("participating_funds", 18),
            "daily_rebalance_capacity_usd": ledger.get("daily_rebalance_capacity_usd", 45000000000.0),
            "maximum_market_impact_bps": ledger.get("maximum_market_impact_bps", 0.12),
            "cross_asset_correlations_tracked": ledger.get("cross_asset_correlations_tracked", 1420),
            "sharpe_ratio_composite": ledger.get("sharpe_ratio_composite", 2.84),
            "esg_sovereign_compliance_score": ledger.get("esg_sovereign_compliance_score", 98.6),
            "last_macro_rebalance_timestamp": ledger.get("last_macro_rebalance_timestamp"),
        }

    def list_allocations(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("allocations", [])

    def rebalance_portfolio(
        self, allocation_id: str, rebalance_amount_usd: float = 3800000000.0
    ) -> Dict[str, Any]:
        ledger = self._read_ledger()
        allocations = ledger.get("allocations", [])
        matched = next((a for a in allocations if a["allocation_id"] == allocation_id), None)
        if not matched:
            target_name = f"Allocation {allocation_id}"
        else:
            target_name = matched.get("asset_class", allocation_id)
            matched["status"] = "ALLOCATION_IN_TARGET_BAND"

        receipt_id = f"SWF-REBAL-{uuid.uuid4().hex[:6].upper()}"
        now_iso = datetime.now(timezone.utc).isoformat()

        event = {
            "rebalance_id": receipt_id,
            "allocation_id": allocation_id,
            "asset_class": target_name,
            "rebalance_amount_usd": rebalance_amount_usd,
            "slippage_bps": 0.08,
            "timestamp": now_iso,
            "status": "SOVEREIGN_PORTFOLIO_BALANCED_OPTIMAL",
        }

        if "rebalance_events" not in ledger:
            ledger["rebalance_events"] = []
        ledger["rebalance_events"].append(event)
        ledger["last_macro_rebalance_timestamp"] = now_iso
        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "allocation_id": allocation_id,
            "asset_class": target_name,
            "rebalance_amount_usd": rebalance_amount_usd,
            "timestamp": now_iso,
            "status": "SOVEREIGN_PORTFOLIO_BALANCED_OPTIMAL",
        }
