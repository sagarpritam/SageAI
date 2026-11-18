import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/finance/sovereign_cobalt_nickel_depository_ledger.json",
    )
)


class SovereignCobaltNickelDepositoryService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "depository_id": "polymetallic-nodule-depository-01",
                "status": "SEABED_NODULE_CRITICAL_MINERALS_ACTIVE",
                "total_stock_cobalt_nickel_tons": 40000.0,
                "depository_valuation_usd": 3200000000.0,
                "cleared_hedging_volume_usd": 1280000000.0,
                "cobalt_metric_tons": 8500.0,
                "nickel_class1_metric_tons": 31500.0,
                "nodule_provenance": "Clarion-Clipperton Zone (CCZ) ISA Certified",
                "participating_battery_gigafactories": 22,
                "average_ore_grade_combined_pct": 3.25,
                "last_depository_audit_timestamp": datetime.now(timezone.utc).isoformat(),
                "vaults": [],
                "hedging_events": [],
            }
        try:
            with open(self.ledger_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_summary(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "depository_id": data.get("depository_id", "polymetallic-nodule-depository-01"),
            "status": data.get("status", "SEABED_NODULE_CRITICAL_MINERALS_ACTIVE"),
            "total_stock_cobalt_nickel_tons": data.get("total_stock_cobalt_nickel_tons", 40000.0),
            "depository_valuation_usd": data.get("depository_valuation_usd", 3200000000.0),
            "cleared_hedging_volume_usd": data.get("cleared_hedging_volume_usd", 1280000000.0),
            "cobalt_metric_tons": data.get("cobalt_metric_tons", 8500.0),
            "nickel_class1_metric_tons": data.get("nickel_class1_metric_tons", 31500.0),
            "nodule_provenance": data.get("nodule_provenance", "Clarion-Clipperton Zone (CCZ) ISA Certified"),
            "participating_battery_gigafactories": data.get("participating_battery_gigafactories", 22),
            "average_ore_grade_combined_pct": data.get("average_ore_grade_combined_pct", 3.25),
            "last_depository_audit_timestamp": data.get(
                "last_depository_audit_timestamp", datetime.now(timezone.utc).isoformat()
            ),
            "vaults_count": len(data.get("vaults", [])),
            "recent_events": data.get("hedging_events", [])[-5:],
        }

    def list_vaults(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("vaults", [])

    def settle_hedging(
        self,
        vault_id: str = "nodule-vault-manzanillo-01",
        settlement_usd: float = 65000000.0,
        cobalt_tons: float = 75.0,
        nickel_tons: float = 325.0,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        vaults = data.get("vaults", [])
        target = next((v for v in vaults if v.get("vault_id") == vault_id), None)
        vault_name = target.get("name", vault_id) if target else vault_id

        event_id = f"NODULE-SETTLE-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": event_id,
            "vault_id": vault_id,
            "vault_name": vault_name,
            "settlement_usd": settlement_usd,
            "cobalt_tons_allocated": cobalt_tons,
            "nickel_tons_allocated": nickel_tons,
            "timestamp": timestamp,
            "status": "BATTERY_MINERALS_HEDGING_SETTLED",
        }

        if "hedging_events" not in data:
            data["hedging_events"] = []
        data["hedging_events"].append(event)
        data["last_depository_audit_timestamp"] = timestamp
        data["cleared_hedging_volume_usd"] = (
            data.get("cleared_hedging_volume_usd", 1280000000.0) + settlement_usd
        )

        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "vault_id": vault_id,
            "vault_name": vault_name,
            "settlement_usd": settlement_usd,
            "cobalt_tons_allocated": cobalt_tons,
            "nickel_tons_allocated": nickel_tons,
            "status": "BATTERY_MINERALS_HEDGING_SETTLED",
            "timestamp": timestamp,
        }
