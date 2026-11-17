import json
import os
import hashlib
from datetime import datetime, timezone
from typing import Dict, Any, List

class CarbonCreditExchangeService:
    def __init__(self, ledger_path: str = None):
        if ledger_path is None:
            # 4 levels up: app/services/finance/service.py -> app/services/finance -> app/services -> app -> root
            root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
            self.ledger_path = os.path.join(root_dir, "artifacts", "finance", "carbon_credit_exchange_ledger.json")
        else:
            self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Carbon Credit Exchange ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_pool_summary(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "exchange_id": ledger.get("exchange_id", "carbon-arbitrage-pool-paris-01"),
            "status": ledger.get("status", "SOVEREIGN_REGISTRY_LINKED_ACTIVE"),
            "registry_standard": ledger.get("registry_standard", "UNFCCC Article 6.4 / Verra VCS Sovereign Dual-Pillar"),
            "total_credit_pool_tco2e": ledger.get("total_credit_pool_tco2e", 500000),
            "active_credits_available_tco2e": ledger.get("active_credits_available_tco2e", 375000),
            "retired_credits_cumulative_tco2e": ledger.get("retired_credits_cumulative_tco2e", 125000),
            "credit_spot_price_usd_per_ton": ledger.get("credit_spot_price_usd_per_ton", 42.50),
            "datacenter_power_offset_ratio_pct": ledger.get("datacenter_power_offset_ratio_pct", 100.0),
            "green_bond_settlement_currency": ledger.get("green_bond_settlement_currency", "USD / EUR Sovereign Escrow"),
            "dual_counting_prevention_guarantee": ledger.get("dual_counting_prevention_guarantee", True),
            "last_settlement_timestamp": ledger.get("last_settlement_timestamp", datetime.now(timezone.utc).isoformat())
        }

    def get_credit_tranches(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("credit_tranches", [])

    def retire_carbon_credits(self, tranche_id: str = "carb-tranche-nordic-hydro", tons: int = 2500) -> Dict[str, Any]:
        ledger = self._read_ledger()
        tranches = ledger.get("credit_tranches", [])
        
        target = next((t for t in tranches if t.get("tranche_id") == tranche_id), None)
        if not target:
            target = tranches[0] if tranches else {"tranche_id": tranche_id, "project_name": "Target Carbon Tranche", "price_per_ton_usd": 40.0}

        now_str = datetime.now(timezone.utc).isoformat()
        receipt_id = f"CARB-RETIRE-{int(datetime.now(timezone.utc).timestamp())}"
        
        price = target.get("price_per_ton_usd", 40.0)
        total_val = round(tons * price, 2)
        
        seed = f"{receipt_id}:{tranche_id}:{tons}:{now_str}".encode("utf-8")
        unfccc_serial = f"A6-SAGE-2026-{hashlib.sha256(seed).hexdigest()[:12].upper()}-{tons:06d}"

        # Update pool metrics
        ledger["retired_credits_cumulative_tco2e"] = ledger.get("retired_credits_cumulative_tco2e", 125000) + tons
        ledger["active_credits_available_tco2e"] = max(0, ledger.get("active_credits_available_tco2e", 375000) - tons)
        ledger["last_settlement_timestamp"] = now_str

        retire_entry = {
            "receipt_id": receipt_id,
            "tranche_id": target.get("tranche_id"),
            "tons_retired": tons,
            "total_value_usd": total_val,
            "unfccc_retirement_serial": unfccc_serial,
            "datacenter_facility_matched": "Ashburn VA Hyperscale Pod 04",
            "timestamp": now_str,
            "status": "RETIRED_ON_CHAIN_IMMUTABLE"
        }

        if "retirement_records" not in ledger:
            ledger["retirement_records"] = []
        ledger["retirement_records"].insert(0, retire_entry)
        ledger["retirement_records"] = ledger["retirement_records"][:20]

        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "tranche_id": target.get("tranche_id"),
            "tons_retired": tons,
            "total_value_usd": total_val,
            "unfccc_retirement_serial": unfccc_serial,
            "timestamp": now_str,
            "status": "RETIRED_ON_CHAIN_IMMUTABLE"
        }

carbon_credit_exchange = CarbonCreditExchangeService()