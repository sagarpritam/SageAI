import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/security/galactic_qkd_ledger.json",
    )
)


class GalacticQKDRepeaterService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "constellation_system_id": "galactic-qkd-orion-01",
                "status": "ORION_CYGNUS_QKD_ENTANGLEMENT_ACTIVE",
                "repeater_topology": "Relativistic Entanglement-Swapping Soliton Laser Satellites",
                "arm_coverage_range_lightyears": 10000.0,
                "bell_state_fidelity_pct": 99.9995,
                "quantum_key_distribution_rate_gbps": 480.0,
                "active_stellar_sectors": 64,
                "eavesdropping_qber_threshold_pct": 0.0002,
                "total_distributed_keys": 450000000000,
                "last_key_distribution_timestamp": datetime.now(timezone.utc).isoformat(),
                "constellations": [],
                "distribution_events": [],
            }
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_posture(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "constellation_system_id": data.get("constellation_system_id", "galactic-qkd-orion-01"),
            "status": data.get("status", "ORION_CYGNUS_QKD_ENTANGLEMENT_ACTIVE"),
            "repeater_topology": data.get(
                "repeater_topology",
                "Relativistic Entanglement-Swapping Soliton Laser Satellites",
            ),
            "arm_coverage_range_lightyears": data.get("arm_coverage_range_lightyears", 10000.0),
            "bell_state_fidelity_pct": data.get("bell_state_fidelity_pct", 99.9995),
            "quantum_key_distribution_rate_gbps": data.get("quantum_key_distribution_rate_gbps", 480.0),
            "active_stellar_sectors": data.get("active_stellar_sectors", 64),
            "eavesdropping_qber_threshold_pct": data.get("eavesdropping_qber_threshold_pct", 0.0002),
            "total_distributed_keys": data.get("total_distributed_keys", 450000000000),
            "last_key_distribution_timestamp": data.get(
                "last_key_distribution_timestamp",
                datetime.now(timezone.utc).isoformat(),
            ),
            "constellations_count": len(data.get("constellations", [])),
            "recent_distributions": data.get("distribution_events", [])[-5:],
        }

    def list_constellations(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("constellations", [])

    def distribute_keys(
        self,
        constellation_id: str = "const-sol-centauri-arc",
        keys_batch_size: int = 1000000,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        constellations = data.get("constellations", [])
        matched = next((c for c in constellations if c.get("constellation_id") == constellation_id), None)
        name = matched.get("name") if matched else "Sol-Alpha Centauri Local Interstellar Arc"
        sector = matched.get("sector") if matched else "Sector 001 (Solar Neighborhood)"
        qber = matched.get("qber_pct", 0.0001) if matched else 0.0001

        distribution_id = f"qkd-dist-{uuid.uuid4().hex[:8]}"
        timestamp = datetime.now(timezone.utc).isoformat()

        receipt = {
            "distribution_id": distribution_id,
            "constellation_id": constellation_id,
            "constellation_name": name,
            "target_sector": sector,
            "keys_distributed": int(keys_batch_size),
            "qber_pct": float(qber),
            "bell_fidelity_pct": 99.9998,
            "eavesdropping_detected": False,
            "key_exchange_cipher": "One-Time Pad Vernam Reversible QKD",
            "timestamp": timestamp,
            "status": "GALACTIC_KEYS_DISTRIBUTED",
            "success": True,
        }

        data["total_distributed_keys"] = (
            data.get("total_distributed_keys", 450000000000) + int(keys_batch_size)
        )
        data["last_key_distribution_timestamp"] = timestamp
        if "distribution_events" not in data:
            data["distribution_events"] = []
        data["distribution_events"].append(receipt)
        self._write_ledger(data)
        return receipt
