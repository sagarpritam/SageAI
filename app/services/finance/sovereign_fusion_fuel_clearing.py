import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/finance/sovereign_fusion_fuel_ledger.json",
    )
)


class SovereignFusionFuelClearingService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "clearinghouse_id": "fusion-fuel-clearinghouse-01",
                "status": "BASEL_III_FUSION_RESERVE_ACTIVE",
                "regulatory_framework": "Basel III Extra-Planetary Sovereign Fuel Accord",
                "total_custodial_deuterium_kg": 18000.0,
                "total_custodial_helium3_kg": 7000.0,
                "aggregate_thermal_energy_petajoules": 18500.0,
                "clearinghouse_valuation_usd": 6800000000.0,
                "cleared_power_purchase_hedging_usd": 2450000000.0,
                "deuterium_purity_pct": 99.995,
                "helium3_purity_pct": 99.999,
                "participating_fusion_giga_reactors": 22,
                "last_custodial_assay_timestamp": datetime.now(timezone.utc).isoformat(),
                "vaults": [],
                "clearing_events": [],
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
            "clearinghouse_id": data.get("clearinghouse_id", "fusion-fuel-clearinghouse-01"),
            "status": data.get("status", "BASEL_III_FUSION_RESERVE_ACTIVE"),
            "regulatory_framework": data.get("regulatory_framework", "Basel III Extra-Planetary Sovereign Fuel Accord"),
            "total_custodial_deuterium_kg": data.get("total_custodial_deuterium_kg", 18000.0),
            "total_custodial_helium3_kg": data.get("total_custodial_helium3_kg", 7000.0),
            "aggregate_thermal_energy_petajoules": data.get("aggregate_thermal_energy_petajoules", 18500.0),
            "clearinghouse_valuation_usd": data.get("clearinghouse_valuation_usd", 6800000000.0),
            "cleared_power_purchase_hedging_usd": data.get("cleared_power_purchase_hedging_usd", 2450000000.0),
            "deuterium_purity_pct": data.get("deuterium_purity_pct", 99.995),
            "helium3_purity_pct": data.get("helium3_purity_pct", 99.999),
            "participating_fusion_giga_reactors": data.get("participating_fusion_giga_reactors", 22),
            "last_custodial_assay_timestamp": data.get("last_custodial_assay_timestamp", datetime.now(timezone.utc).isoformat()),
            "vaults_count": len(data.get("vaults", [])),
            "recent_events": data.get("clearing_events", [])[-5:],
        }

    def list_vaults(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("vaults", [])

    def settle_forward(
        self,
        vault_id: str = "fusion-vault-cadarache-01",
        settlement_usd: float = 65000000.0,
        deuterium_kg: float = 120.0,
        helium3_kg: float = 45.0,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        vaults = data.get("vaults", [])
        target = next((v for v in vaults if v.get("vault_id") == vault_id), None)
        vault_name = target.get("name", vault_id) if target else vault_id

        event_id = f"FUS-CLR-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()

        event = {
            "receipt_id": event_id,
            "vault_id": vault_id,
            "vault_name": vault_name,
            "settlement_usd": settlement_usd,
            "deuterium_kg_allocated": deuterium_kg,
            "helium3_kg_allocated": helium3_kg,
            "counterparty_giga_grid": "Western European 15 GW Magnetically Confined Fusion Grid",
            "status": "FUSION_FUEL_FORWARD_SETTLED",
            "timestamp": timestamp,
        }

        data.setdefault("clearing_events", []).append(event)
        data["last_custodial_assay_timestamp"] = timestamp
        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "vault_id": vault_id,
            "vault_name": vault_name,
            "settlement_usd": settlement_usd,
            "deuterium_kg_allocated": deuterium_kg,
            "helium3_kg_allocated": helium3_kg,
            "status": "FUSION_FUEL_FORWARD_SETTLED",
            "timestamp": timestamp,
        }
