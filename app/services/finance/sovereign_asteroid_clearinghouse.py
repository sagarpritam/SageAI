import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/finance/sovereign_asteroid_clearing_ledger.json",
    )
)


class SovereignAsteroidClearingService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "clearinghouse_id": "asteroid-platinum-nickel-clearing-01",
                "status": "ORBITAL_METALLIC_OFFTAKE_ACTIVE",
                "total_custodial_asteroid_mass_million_tons": 450.0,
                "assayed_platinum_group_tons": 2800.0,
                "assayed_high_purity_nickel_tons": 32000000.0,
                "clearinghouse_valuation_usd": 7200000000.0,
                "cleared_forward_settlements_usd": 2850000000.0,
                "participating_aerospace_smelters": 16,
                "active_orbital_assay_drones": 32,
                "spectral_survey_verification_standard": "SmassII-M Type Asteroid Optical Polarimetry",
                "last_custodial_assay_timestamp": datetime.now(timezone.utc).isoformat(),
                "asteroids": [],
                "voucher_settlements": [],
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
            "clearinghouse_id": data.get("clearinghouse_id", "asteroid-platinum-nickel-clearing-01"),
            "status": data.get("status", "ORBITAL_METALLIC_OFFTAKE_ACTIVE"),
            "total_custodial_asteroid_mass_million_tons": data.get("total_custodial_asteroid_mass_million_tons", 450.0),
            "assayed_platinum_group_tons": data.get("assayed_platinum_group_tons", 2800.0),
            "assayed_high_purity_nickel_tons": data.get("assayed_high_purity_nickel_tons", 32000000.0),
            "clearinghouse_valuation_usd": data.get("clearinghouse_valuation_usd", 7200000000.0),
            "cleared_forward_settlements_usd": data.get("cleared_forward_settlements_usd", 2850000000.0),
            "participating_aerospace_smelters": data.get("participating_aerospace_smelters", 16),
            "active_orbital_assay_drones": data.get("active_orbital_assay_drones", 32),
            "spectral_survey_verification_standard": data.get("spectral_survey_verification_standard", "SmassII-M Type Asteroid Optical Polarimetry"),
            "last_custodial_assay_timestamp": data.get("last_custodial_assay_timestamp", datetime.now(timezone.utc).isoformat()),
            "asteroids_count": len(data.get("asteroids", [])),
            "recent_events": data.get("voucher_settlements", [])[-5:],
        }

    def list_asteroids(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("asteroids", [])

    def settle_voucher(
        self,
        asteroid_id: str = "nea-1986-da-01",
        settlement_usd: float = 85000000.0,
        platinum_tons: float = 35.0,
        nickel_tons: float = 42000.0,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        asteroids = data.get("asteroids", [])
        target = next((a for a in asteroids if a.get("asteroid_id") == asteroid_id), None)
        asteroid_name = target.get("name", asteroid_id) if target else asteroid_id

        event_id = f"AST-VCHR-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()

        event = {
            "receipt_id": event_id,
            "asteroid_id": asteroid_id,
            "asteroid_name": asteroid_name,
            "settlement_usd": settlement_usd,
            "platinum_tons_allocated": platinum_tons,
            "nickel_tons_allocated": nickel_tons,
            "smelter_counterparty": "Tokyo Orbital Foundry & Space Manufacturing Consortium",
            "timestamp": timestamp,
            "status": "ASTEROID_OFFTAKE_VOUCHER_SETTLED",
        }

        data.setdefault("voucher_settlements", []).append(event)
        data["last_custodial_assay_timestamp"] = timestamp
        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "asteroid_id": asteroid_id,
            "asteroid_name": asteroid_name,
            "settlement_usd": settlement_usd,
            "platinum_tons_allocated": platinum_tons,
            "nickel_tons_allocated": nickel_tons,
            "status": "ASTEROID_OFFTAKE_VOUCHER_SETTLED",
            "timestamp": timestamp,
        }
