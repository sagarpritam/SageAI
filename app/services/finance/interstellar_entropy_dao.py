import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/finance/interstellar_entropy_dao_ledger.json",
    )
)


class InterstellarEntropyDAOService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "dao_system_id": "entropy-dao-basel7-01",
                "status": "BASEL_VII_ENTROPY_OFFSET_TRADING_ACTIVE",
                "treaty_framework": "Basel VII Interstellar Environmental & Thermodynamic Accord",
                "underwritten_offset_collateral_usd": 320000000000.0,
                "neutralized_thermal_waste_petawatts": 12500.0,
                "daily_entropy_cleared_terajoules": 85000000.0,
                "molecular_cloud_carbon_sequestration_gt": 450.0,
                "active_participating_sovereign_daos": 42,
                "entropy_debit_credit_ratio": 1.45,
                "last_entropy_retirement_timestamp": datetime.now(timezone.utc).isoformat(),
                "vaults": [],
                "retirement_events": [],
            }
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_summary(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "dao_system_id": data.get("dao_system_id", "entropy-dao-basel7-01"),
            "status": data.get("status", "BASEL_VII_ENTROPY_OFFSET_TRADING_ACTIVE"),
            "treaty_framework": data.get(
                "treaty_framework",
                "Basel VII Interstellar Environmental & Thermodynamic Accord",
            ),
            "underwritten_offset_collateral_usd": data.get("underwritten_offset_collateral_usd", 320000000000.0),
            "neutralized_thermal_waste_petawatts": data.get("neutralized_thermal_waste_petawatts", 12500.0),
            "daily_entropy_cleared_terajoules": data.get("daily_entropy_cleared_terajoules", 85000000.0),
            "molecular_cloud_carbon_sequestration_gt": data.get("molecular_cloud_carbon_sequestration_gt", 450.0),
            "active_participating_sovereign_daos": data.get("active_participating_sovereign_daos", 42),
            "entropy_debit_credit_ratio": data.get("entropy_debit_credit_ratio", 1.45),
            "last_entropy_retirement_timestamp": data.get(
                "last_entropy_retirement_timestamp",
                datetime.now(timezone.utc).isoformat(),
            ),
            "vaults_count": len(data.get("vaults", [])),
            "recent_retirements": data.get("retirement_events", [])[-5:],
        }

    def list_vaults(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("vaults", [])

    def retire_entropy_offset(
        self,
        vault_id: str = "vault-orion-cloud-01",
        entropy_petajoules: float = 12000.0,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        vaults = data.get("vaults", [])
        matched = next((v for v in vaults if v.get("vault_id") == vault_id), None)
        vault_name = matched.get("name") if matched else "Orion Molecular Cloud Thermal Sink Vault"
        price_per_pj = matched.get("price_per_petajoule_usd", 18500.0) if matched else 18500.0

        retirement_id = f"dao-retire-{uuid.uuid4().hex[:8]}"
        timestamp = datetime.now(timezone.utc).isoformat()
        settlement_usd = float(entropy_petajoules) * float(price_per_pj)

        receipt = {
            "retirement_id": retirement_id,
            "vault_id": vault_id,
            "vault_name": vault_name,
            "entropy_retired_petajoules": float(entropy_petajoules),
            "settlement_usd": float(settlement_usd),
            "offset_certificate_id": f"CERT-BASEL7-{uuid.uuid4().hex[:6].upper()}",
            "carbon_equivalent_sequestration_megatons": float(entropy_petajoules * 0.45),
            "timestamp": timestamp,
            "status": "ENTROPY_OFFSET_RETIRED_SEALED",
            "success": True,
        }

        data["daily_entropy_cleared_terajoules"] = (
            data.get("daily_entropy_cleared_terajoules", 85000000.0)
            + float(entropy_petajoules * 1000.0)
        )
        data["last_entropy_retirement_timestamp"] = timestamp
        if "retirement_events" not in data:
            data["retirement_events"] = []
        data["retirement_events"].append(receipt)
        self._write_ledger(data)
        return receipt
