import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/finance/sovereign_platinum_iridium_depository_ledger.json",
    )
)


class SovereignPlatinumIridiumDepositoryService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "depository_id": "platinum-iridium-catalyst-clearing-01",
                "status": "GREEN_HYDROGEN_CATALYST_CUSTODY_ACTIVE",
                "total_iridium_troy_oz": 15000.0,
                "total_platinum_troy_oz": 65000.0,
                "depository_valuation_usd": 3600000000.0,
                "cleared_pem_electrolyzer_hedging_usd": 1440000000.0,
                "iridium_purity_pct": 99.99,
                "platinum_purity_pct": 99.995,
                "participating_electrolyzer_giga_grids": 18,
                "supported_green_h2_capacity_gw": 24.5,
                "last_depository_audit_timestamp": datetime.now(timezone.utc).isoformat(),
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
            "depository_id": data.get("depository_id", "platinum-iridium-catalyst-clearing-01"),
            "status": data.get("status", "GREEN_HYDROGEN_CATALYST_CUSTODY_ACTIVE"),
            "total_iridium_troy_oz": data.get("total_iridium_troy_oz", 15000.0),
            "total_platinum_troy_oz": data.get("total_platinum_troy_oz", 65000.0),
            "depository_valuation_usd": data.get("depository_valuation_usd", 3600000000.0),
            "cleared_pem_electrolyzer_hedging_usd": data.get("cleared_pem_electrolyzer_hedging_usd", 1440000000.0),
            "iridium_purity_pct": data.get("iridium_purity_pct", 99.99),
            "platinum_purity_pct": data.get("platinum_purity_pct", 99.995),
            "participating_electrolyzer_giga_grids": data.get("participating_electrolyzer_giga_grids", 18),
            "supported_green_h2_capacity_gw": data.get("supported_green_h2_capacity_gw", 24.5),
            "last_depository_audit_timestamp": data.get(
                "last_depository_audit_timestamp", datetime.now(timezone.utc).isoformat()
            ),
            "vaults_count": len(data.get("vaults", [])),
            "recent_events": data.get("clearing_events", [])[-5:],
        }

    def list_vaults(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("vaults", [])

    def settle_catalyst(
        self,
        vault_id: str = "pgm-vault-zurich-freeport-01",
        settlement_usd: float = 72000000.0,
        iridium_oz: float = 300.0,
        platinum_oz: float = 1200.0,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        vaults = data.get("vaults", [])
        target = next((v for v in vaults if v.get("vault_id") == vault_id), None)
        vault_name = target.get("name", vault_id) if target else vault_id

        event_id = f"PGM-CLR-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": event_id,
            "vault_id": vault_id,
            "vault_name": vault_name,
            "settlement_usd": settlement_usd,
            "iridium_oz_allocated": iridium_oz,
            "platinum_oz_allocated": platinum_oz,
            "timestamp": timestamp,
            "status": "HYDROGEN_CATALYST_FORWARD_SETTLED",
        }

        if "clearing_events" not in data:
            data["clearing_events"] = []
        data["clearing_events"].append(event)
        data["last_depository_audit_timestamp"] = timestamp
        data["cleared_pem_electrolyzer_hedging_usd"] = (
            data.get("cleared_pem_electrolyzer_hedging_usd", 1440000000.0) + settlement_usd
        )

        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "vault_id": vault_id,
            "vault_name": vault_name,
            "settlement_usd": settlement_usd,
            "iridium_oz_allocated": iridium_oz,
            "platinum_oz_allocated": platinum_oz,
            "status": "HYDROGEN_CATALYST_FORWARD_SETTLED",
            "timestamp": timestamp,
        }
