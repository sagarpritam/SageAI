import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/finance/sovereign_neodymium_depository_ledger.json",
    )
)


class SovereignNeodymiumDepositoryService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "depository_id": "sovereign-neodymium-depository-01",
                "status": "RARE_EARTH_PERMANENT_MAGNET_CUSTODY_ACTIVE",
                "total_stock_ndfeb_metric_tons": 12000.0,
                "depository_valuation_usd": 4800000000.0,
                "allocated_forward_offtake_usd": 1920000000.0,
                "dysprosium_terbium_heavy_fraction_pct": 14.5,
                "licensed_strategic_vaults": 4,
                "participating_turbine_defense_oems": 28,
                "remanence_br_tesla": 1.48,
                "coercivity_hcj_ka_per_m": 2400.0,
                "last_depository_audit_timestamp": datetime.now(timezone.utc).isoformat(),
                "vaults": [],
                "offtake_events": [],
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
            "depository_id": data.get("depository_id", "sovereign-neodymium-depository-01"),
            "status": data.get("status", "RARE_EARTH_PERMANENT_MAGNET_CUSTODY_ACTIVE"),
            "total_stock_ndfeb_metric_tons": data.get("total_stock_ndfeb_metric_tons", 12000.0),
            "depository_valuation_usd": data.get("depository_valuation_usd", 4800000000.0),
            "allocated_forward_offtake_usd": data.get("allocated_forward_offtake_usd", 1920000000.0),
            "dysprosium_terbium_heavy_fraction_pct": data.get("dysprosium_terbium_heavy_fraction_pct", 14.5),
            "licensed_strategic_vaults": data.get("licensed_strategic_vaults", 4),
            "participating_turbine_defense_oems": data.get("participating_turbine_defense_oems", 28),
            "remanence_br_tesla": data.get("remanence_br_tesla", 1.48),
            "coercivity_hcj_ka_per_m": data.get("coercivity_hcj_ka_per_m", 2400.0),
            "last_depository_audit_timestamp": data.get(
                "last_depository_audit_timestamp", datetime.now(timezone.utc).isoformat()
            ),
            "vaults_count": len(data.get("vaults", [])),
            "recent_events": data.get("offtake_events", [])[-5:],
        }

    def list_vaults(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("vaults", [])

    def settle_offtake(
        self,
        vault_id: str = "ndfeb-depot-rotterdam-01",
        settlement_usd: float = 85000000.0,
        ndfeb_metric_tons: float = 212.5,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        vaults = data.get("vaults", [])
        target = next((v for v in vaults if v.get("vault_id") == vault_id), None)
        vault_name = target.get("name", vault_id) if target else vault_id

        event_id = f"NDFEB-SETTLE-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": event_id,
            "vault_id": vault_id,
            "vault_name": vault_name,
            "settlement_usd": settlement_usd,
            "ndfeb_metric_tons_allocated": ndfeb_metric_tons,
            "timestamp": timestamp,
            "status": "PERMANENT_MAGNET_OFFTAKE_SETTLED",
        }

        if "offtake_events" not in data:
            data["offtake_events"] = []
        data["offtake_events"].append(event)
        data["last_depository_audit_timestamp"] = timestamp
        data["allocated_forward_offtake_usd"] = (
            data.get("allocated_forward_offtake_usd", 1920000000.0) + settlement_usd
        )

        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "vault_id": vault_id,
            "vault_name": vault_name,
            "settlement_usd": settlement_usd,
            "ndfeb_metric_tons_allocated": ndfeb_metric_tons,
            "status": "PERMANENT_MAGNET_OFFTAKE_SETTLED",
            "timestamp": timestamp,
        }
