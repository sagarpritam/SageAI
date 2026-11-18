import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/finance/sovereign_helium3_depository_ledger.json",
    )
)


class SovereignHelium3DepositoryService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "depository_id": "lunar-helium3-clearinghouse-01",
                "status": "LUNAR_REGOLITH_HE3_CUSTODY_ACTIVE",
                "total_allocated_he3_kg": 2500.0,
                "fusion_energy_equivalent_petajoules": 2150.0,
                "depository_valuation_usd": 25000000000.0,
                "cleared_fusion_futures_volume_usd": 6250000000.0,
                "isotopic_purity_pct": 99.9995,
                "lunar_mining_surface_concessions": 6,
                "participating_sovereign_fusion_grids": 16,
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
            "depository_id": data.get("depository_id", "lunar-helium3-clearinghouse-01"),
            "status": data.get("status", "LUNAR_REGOLITH_HE3_CUSTODY_ACTIVE"),
            "total_allocated_he3_kg": data.get("total_allocated_he3_kg", 2500.0),
            "fusion_energy_equivalent_petajoules": data.get("fusion_energy_equivalent_petajoules", 2150.0),
            "depository_valuation_usd": data.get("depository_valuation_usd", 25000000000.0),
            "cleared_fusion_futures_volume_usd": data.get("cleared_fusion_futures_volume_usd", 6250000000.0),
            "isotopic_purity_pct": data.get("isotopic_purity_pct", 99.9995),
            "lunar_mining_surface_concessions": data.get("lunar_mining_surface_concessions", 6),
            "participating_sovereign_fusion_grids": data.get("participating_sovereign_fusion_grids", 16),
            "last_depository_audit_timestamp": data.get(
                "last_depository_audit_timestamp", datetime.now(timezone.utc).isoformat()
            ),
            "vaults_count": len(data.get("vaults", [])),
            "recent_events": data.get("clearing_events", [])[-5:],
        }

    def list_vaults(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("vaults", [])

    def settle_forward(
        self,
        vault_id: str = "he3-vault-shackleton-01",
        settlement_usd: float = 100000000.0,
        he3_kg_allocated: float = 10.0,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        vaults = data.get("vaults", [])
        target = next((v for v in vaults if v.get("vault_id") == vault_id), None)
        vault_name = target.get("name", vault_id) if target else vault_id

        event_id = f"HE3-CLR-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": event_id,
            "vault_id": vault_id,
            "vault_name": vault_name,
            "settlement_usd": settlement_usd,
            "he3_kg_allocated": he3_kg_allocated,
            "timestamp": timestamp,
            "status": "HELIUM3_FUSION_FORWARD_SETTLED",
        }

        if "clearing_events" not in data:
            data["clearing_events"] = []
        data["clearing_events"].append(event)
        data["last_depository_audit_timestamp"] = timestamp
        data["cleared_fusion_futures_volume_usd"] = (
            data.get("cleared_fusion_futures_volume_usd", 6250000000.0) + settlement_usd
        )

        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "vault_id": vault_id,
            "vault_name": vault_name,
            "settlement_usd": settlement_usd,
            "he3_kg_allocated": he3_kg_allocated,
            "status": "HELIUM3_FUSION_FORWARD_SETTLED",
            "timestamp": timestamp,
        }
