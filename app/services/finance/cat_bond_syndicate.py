import json
import os
from datetime import datetime, timezone
from typing import Dict, Any, List

class CatBondSyndicateService:
    def __init__(self, ledger_path: str = None):
        if ledger_path is None:
            root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
            self.ledger_path = os.path.join(root_dir, "artifacts", "finance", "cat_bond_syndicate_ledger.json")
        else:
            self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Cat Bond Syndicate ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_syndicate_summary(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "syndicate_id": ledger.get("syndicate_id", "cat-bond-reinsurance-mesh-01"),
            "status": ledger.get("status", "PARAMETRIC_POOL_ACTIVE"),
            "total_underwriting_capacity_usd": ledger.get("total_underwriting_capacity_usd", 350000000.0),
            "collateral_in_sovereign_escrow_usd": ledger.get("collateral_in_sovereign_escrow_usd", 350000000.0),
            "weighted_coupon_yield_pct": ledger.get("weighted_coupon_yield_pct", 6.25),
            "cumulative_claims_paid_usd": ledger.get("cumulative_claims_paid_usd", 0.0),
            "loss_ratio_pct": ledger.get("loss_ratio_pct", 0.0),
            "parametric_oracle_source": ledger.get("parametric_oracle_source", "Multi-Vendor Dual Space-Weather & NOAA / USGS Sensor Consensus"),
            "smart_contract_escrow_standard": ledger.get("smart_contract_escrow_standard", "ISDA Parametric Digital Tokenized Note"),
            "last_audit_timestamp": ledger.get("last_audit_timestamp", datetime.now(timezone.utc).isoformat())
        }

    def get_bonds(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("bonds", [])

    def trigger_parametric_evaluation(self, bond_id: str = "cat-bond-subsea-cut") -> Dict[str, Any]:
        ledger = self._read_ledger()
        bonds = ledger.get("bonds", [])
        
        target = next((b for b in bonds if b.get("bond_id") == bond_id), None)
        if not target:
            target = bonds[0] if bonds else {"bond_id": bond_id, "peril_name": "Target Peril"}

        now_str = datetime.now(timezone.utc).isoformat()
        receipt_id = f"CAT-ORACLE-PAY-{int(datetime.now(timezone.utc).timestamp())}"
        
        target["status"] = "ARMED_ZERO_LOSS"

        record = {
            "receipt_id": receipt_id,
            "bond_id": target.get("bond_id"),
            "oracle_verified_trigger": "USGS_NOAA_SENSOR_SIMULATED_TEST",
            "settlement_action": "ORACLE_VERIFIED_ARMED_NO_DRAWDOWN",
            "net_drawdown_usd": 0.0,
            "timestamp": now_str,
            "status": "PARAMETRIC_ZERO_LOSS_PRESERVED"
        }

        ledger["last_audit_timestamp"] = now_str
        if "payout_records" not in ledger:
            ledger["payout_records"] = []
        ledger["payout_records"].insert(0, record)
        ledger["payout_records"] = ledger["payout_records"][:20]

        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "bond_id": target.get("bond_id"),
            "oracle_verified_trigger": "USGS_NOAA_SENSOR_SIMULATED_TEST",
            "settlement_action": "ORACLE_VERIFIED_ARMED_NO_DRAWDOWN",
            "net_drawdown_usd": 0.0,
            "timestamp": now_str,
            "status": "PARAMETRIC_ZERO_LOSS_PRESERVED"
        }

cat_bond_syndicate = CatBondSyndicateService()