import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/security/casimir_vacuum_entropy_ledger.json",
    )
)


class CasimirVacuumEntropyService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "beacon_system_id": "casimir-vacuum-entropy-beacon-01",
                "status": "ZERO_POINT_FLUCTUATION_HARVESTING_ACTIVE",
                "cavity_architecture": "Sub-10nm Dynamic Casimir Graphene-Gold Microcavity Array",
                "operating_gap_nanometers": 7.4,
                "entropy_sampling_rate_gbps": 120.0,
                "vacuum_negative_energy_density_j_m3": -1.85e-6,
                "active_microcavity_dies": 64,
                "quantum_indeterminacy_purity_pct": 99.99999,
                "thermal_noise_suppression_db": 84.5,
                "last_entropy_sample_timestamp": datetime.now(timezone.utc).isoformat(),
                "cavities": [],
                "sample_events": [],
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

    def get_posture(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "beacon_system_id": data.get("beacon_system_id", "casimir-vacuum-entropy-beacon-01"),
            "status": data.get("status", "ZERO_POINT_FLUCTUATION_HARVESTING_ACTIVE"),
            "cavity_architecture": data.get("cavity_architecture", "Sub-10nm Dynamic Casimir Graphene-Gold Microcavity Array"),
            "operating_gap_nanometers": data.get("operating_gap_nanometers", 7.4),
            "entropy_sampling_rate_gbps": data.get("entropy_sampling_rate_gbps", 120.0),
            "vacuum_negative_energy_density_j_m3": data.get("vacuum_negative_energy_density_j_m3", -1.85e-6),
            "active_microcavity_dies": data.get("active_microcavity_dies", 64),
            "quantum_indeterminacy_purity_pct": data.get("quantum_indeterminacy_purity_pct", 99.99999),
            "thermal_noise_suppression_db": data.get("thermal_noise_suppression_db", 84.5),
            "last_entropy_sample_timestamp": data.get("last_entropy_sample_timestamp", datetime.now(timezone.utc).isoformat()),
            "cavities_count": len(data.get("cavities", [])),
            "recent_events": data.get("sample_events", [])[-5:],
        }

    def list_cavities(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("cavities", [])

    def sample_entropy(
        self, cavity_id: str = "casimir-die-zurich-01", bits: int = 8192
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        cavities = data.get("cavities", [])
        target = next((c for c in cavities if c.get("cavity_id") == cavity_id), None)
        cavity_name = target.get("name", cavity_id) if target else cavity_id

        event_id = f"CASIMIR-SMP-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()
        entropy_hash = f"0x{uuid.uuid4().hex}{uuid.uuid4().hex}".upper()

        event = {
            "event_id": event_id,
            "cavity_id": cavity_id,
            "cavity_name": cavity_name,
            "entropy_bits_sampled": bits,
            "vacuum_field_fluctuation_microvolts": 14.8,
            "quantum_entropy_hash": entropy_hash,
            "status": "VACUUM_ENTROPY_HARVESTED",
            "timestamp": timestamp,
        }

        data.setdefault("sample_events", []).append(event)
        data["last_entropy_sample_timestamp"] = timestamp
        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "cavity_id": cavity_id,
            "cavity_name": cavity_name,
            "entropy_bits_sampled": bits,
            "vacuum_negative_energy_density_j_m3": -1.85e-6,
            "quantum_entropy_hash": entropy_hash,
            "status": "VACUUM_ENTROPY_HARVESTED",
            "timestamp": timestamp,
        }
