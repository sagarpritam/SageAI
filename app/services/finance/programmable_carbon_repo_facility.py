import json
import os
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

LEDGER_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "..",
    "..",
    "artifacts",
    "finance",
    "programmable_carbon_repo_ledger.json",
)


class ProgrammableCarbonRepoService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = os.path.abspath(ledger_path)

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Carbon repo ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_summary(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "facility_id": ledger.get("facility_id", "carbon-repo-liquidity-engine-01"),
            "status": ledger.get("status", "SOVEREIGN_CARBON_REPO_ACTIVE"),
            "total_eligible_carbon_collateral_usd": ledger.get("total_eligible_carbon_collateral_usd", 12400000000.0),
            "active_overnight_repo_volume_usd": ledger.get("active_overnight_repo_volume_usd", 3850000000.0),
            "overnight_repo_rate_pct": ledger.get("overnight_repo_rate_pct", 4.12),
            "haircut_pct": ledger.get("haircut_pct", 2.5),
            "participating_tier1_banks": ledger.get("participating_tier1_banks", 24),
            "verified_geological_co2_certificates_tons": ledger.get("verified_geological_co2_certificates_tons", 15500000.0),
            "sovereign_green_reserve_guarantee": ledger.get("sovereign_green_reserve_guarantee", "BANK_FOR_INTERNATIONAL_SETTLEMENTS_COMPLIANT"),
            "last_repo_settlement_timestamp": ledger.get("last_repo_settlement_timestamp"),
        }

    def list_facilities(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("facilities", [])

    def execute_repo(
        self, facility_id: str, repo_amount_usd: float = 75000000.0
    ) -> Dict[str, Any]:
        ledger = self._read_ledger()
        facilities = ledger.get("facilities", [])
        matched = next((f for f in facilities if f["facility_id"] == facility_id), None)
        if not matched:
            target_name = f"Repo Facility {facility_id}"
        else:
            target_name = matched.get("name", facility_id)
            matched["status"] = "COLLATERALIZED_ACTIVE"

        receipt_id = f"REPO-TX-{uuid.uuid4().hex[:6].upper()}"
        now_iso = datetime.now(timezone.utc).isoformat()
        certs_pledged = (repo_amount_usd / 80.0)

        event = {
            "repo_id": receipt_id,
            "facility_id": facility_id,
            "facility_name": target_name,
            "repo_notional_usd": repo_amount_usd,
            "carbon_certificates_pledged_tons": certs_pledged,
            "repo_rate_pct": 4.12,
            "timestamp": now_iso,
            "status": "CARBON_REPO_LIQUIDITY_DISBURSED",
        }

        if "repo_events" not in ledger:
            ledger["repo_events"] = []
        ledger["repo_events"].append(event)
        ledger["last_repo_settlement_timestamp"] = now_iso
        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "facility_id": facility_id,
            "facility_name": target_name,
            "repo_notional_usd": repo_amount_usd,
            "carbon_certificates_pledged_tons": certs_pledged,
            "timestamp": now_iso,
            "status": "CARBON_REPO_LIQUIDITY_DISBURSED",
        }
