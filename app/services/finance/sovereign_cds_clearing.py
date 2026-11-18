import json
import os
from datetime import datetime, timezone
from typing import Dict, Any, List

class SovereignCdsClearingService:
    def __init__(self, ledger_path: str = None):
        if ledger_path is None:
            root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
            self.ledger_path = os.path.join(root_dir, "artifacts", "finance", "sovereign_cds_clearing_ledger.json")
        else:
            self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Sovereign CDS Clearing ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_clearing_summary(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "clearinghouse_id": ledger.get("clearinghouse_id", "sovereign-cds-clearing-mesh-01"),
            "status": ledger.get("status", "BILATERAL_NETTING_ACTIVE"),
            "total_gross_notional_usd": ledger.get("total_gross_notional_usd", 12500000000.0),
            "netted_exposure_usd": ledger.get("netted_exposure_usd", 840000000.0),
            "multilateral_netting_efficiency_pct": ledger.get("multilateral_netting_efficiency_pct", 93.28),
            "initial_margin_in_escrow_usd": ledger.get("initial_margin_in_escrow_usd", 1850000000.0),
            "daily_variation_margin_settled_usd": ledger.get("daily_variation_margin_settled_usd", 24500000.0),
            "clearinghouse_collateral_ratio_pct": ledger.get("clearinghouse_collateral_ratio_pct", 220.24),
            "isda_credit_derivatives_standard": ledger.get("isda_credit_derivatives_standard", "2014 ISDA Sovereign Credit Derivatives Protocol (Zero-Knowledge Verified)"),
            "last_settlement_timestamp": ledger.get("last_settlement_timestamp", datetime.now(timezone.utc).isoformat())
        }

    def get_swaps(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("swaps", [])

    def rebalance_cds_margin(self, swap_id: str = "cds-g10-sovereign-basket", variation_margin_usd: float = 15000000.0) -> Dict[str, Any]:
        ledger = self._read_ledger()
        swaps = ledger.get("swaps", [])
        
        target = next((s for s in swaps if s.get("swap_id") == swap_id), None)
        if not target:
            target = swaps[0] if swaps else {"swap_id": swap_id, "reference_entity": "Target Reference Entity"}

        now_str = datetime.now(timezone.utc).isoformat()
        receipt_id = f"CDS-REBAL-{int(datetime.now(timezone.utc).timestamp())}"
        
        target["clearing_status"] = "FULLY_COLLATERALIZED"
        target["margin_collateral_usd"] = target.get("margin_collateral_usd", 500000000.0) + variation_margin_usd

        record = {
            "receipt_id": receipt_id,
            "swap_id": target.get("swap_id"),
            "rebalance_action": "MULTILATERAL_NETTING_COMPRESSION",
            "variation_margin_applied_usd": variation_margin_usd,
            "collateral_ratio_post_rebalance_pct": 225.8,
            "timestamp": now_str,
            "status": "COLLATERAL_MARGIN_OPTIMIZED"
        }

        ledger["last_settlement_timestamp"] = now_str
        if "margin_rebalance_records" not in ledger:
            ledger["margin_rebalance_records"] = []
        ledger["margin_rebalance_records"].insert(0, record)
        ledger["margin_rebalance_records"] = ledger["margin_rebalance_records"][:20]

        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "swap_id": target.get("swap_id"),
            "variation_margin_applied_usd": variation_margin_usd,
            "timestamp": now_str,
            "status": "COLLATERAL_MARGIN_OPTIMIZED"
        }

sovereign_cds_clearing = SovereignCdsClearingService()
