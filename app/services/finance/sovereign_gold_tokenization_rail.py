import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/finance/sovereign_gold_tokenization_ledger.json",
    )
)


class SovereignGoldTokenizationService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "vault_system_id": "sovereign-bullion-dvp-engine-01",
                "status": "LBMA_ALLOCATED_BULLION_ACTIVE",
                "total_allocated_gold_metric_tons": 1450.0,
                "custody_vault_locations": "London, Zurich, Singapore, New York",
                "gold_backing_notional_usd": 116000000000.0,
                "tokenized_bullion_supply_oz": 46618500.0,
                "audit_verification_standard": "LBMA_GOOD_DELIVERY_ISO_20022_ATTESTED",
                "instant_dvp_settlement_sla_sec": 1.8,
                "active_participating_central_banks": 32,
                "last_dvp_settlement_timestamp": datetime.now(timezone.utc).isoformat(),
                "vaults": [],
                "dvp_events": [],
            }
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_summary(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "vault_system_id": ledger.get("vault_system_id", "sovereign-bullion-dvp-engine-01"),
            "status": ledger.get("status", "LBMA_ALLOCATED_BULLION_ACTIVE"),
            "total_allocated_gold_metric_tons": ledger.get("total_allocated_gold_metric_tons", 1450.0),
            "custody_vault_locations": ledger.get("custody_vault_locations", "London, Zurich, Singapore, New York"),
            "gold_backing_notional_usd": ledger.get("gold_backing_notional_usd", 116000000000.0),
            "tokenized_bullion_supply_oz": ledger.get("tokenized_bullion_supply_oz", 46618500.0),
            "audit_verification_standard": ledger.get("audit_verification_standard", "LBMA_GOOD_DELIVERY_ISO_20022_ATTESTED"),
            "instant_dvp_settlement_sla_sec": ledger.get("instant_dvp_settlement_sla_sec", 1.8),
            "active_participating_central_banks": ledger.get("active_participating_central_banks", 32),
            "last_dvp_settlement_timestamp": ledger.get("last_dvp_settlement_timestamp"),
        }

    def list_vaults(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("vaults", [])

    def settle_dvp(
        self, vault_id: str, settlement_usd: float = 125000000.0
    ) -> Dict[str, Any]:
        ledger = self._read_ledger()
        vaults = ledger.get("vaults", [])
        matched = next((v for v in vaults if v["vault_id"] == vault_id), None)
        if not matched:
            target_name = f"Vault {vault_id}"
        else:
            target_name = matched.get("name", vault_id)
            matched["status"] = "ALLOCATED_ACTIVE"

        receipt_id = f"GOLD-DVP-{uuid.uuid4().hex[:6].upper()}"
        now_iso = datetime.now(timezone.utc).isoformat()
        oz_transferred = round(settlement_usd / 2488.0, 1)

        event = {
            "event_id": receipt_id,
            "vault_id": vault_id,
            "vault_name": target_name,
            "settlement_usd": settlement_usd,
            "allocated_oz_transferred": oz_transferred,
            "dvp_speed_sec": 1.8,
            "timestamp": now_iso,
            "status": "SOVEREIGN_GOLD_DVP_SETTLED",
        }

        if "dvp_events" not in ledger:
            ledger["dvp_events"] = []
        ledger["dvp_events"].append(event)
        ledger["last_dvp_settlement_timestamp"] = now_iso
        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "vault_id": vault_id,
            "vault_name": target_name,
            "settlement_usd": settlement_usd,
            "allocated_oz_transferred": oz_transferred,
            "dvp_speed_sec": 1.8,
            "timestamp": now_iso,
            "status": "SOVEREIGN_GOLD_DVP_SETTLED",
        }
