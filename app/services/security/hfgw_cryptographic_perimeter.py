import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/security/hfgw_cryptographic_perimeter_ledger.json",
    )
)


class HfgwCryptographicService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "network_id": "hfgw-spacetime-crypto-mesh-01",
                "status": "RELATIVISTIC_SPACETIME_BEACON_SYNCHRONIZED",
                "interferometer_medium": "Superconducting Levitated Nanosphere Laser Interferometry",
                "operating_frequency_ghz": 2.45,
                "strain_sensitivity_h": 1.2e-31,
                "aggregate_beacon_entropy_gbps": 65.0,
                "active_cavity_nodes": 16,
                "spacetime_curvature_jitter_rad": 4.1e-18,
                "electromagnetic_shielding_penetration_pct": 100.0,
                "last_beacon_pulse_timestamp": datetime.now(timezone.utc).isoformat(),
                "interferometers": [],
                "beacon_events": [],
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
            "network_id": data.get("network_id", "hfgw-spacetime-crypto-mesh-01"),
            "status": data.get("status", "RELATIVISTIC_SPACETIME_BEACON_SYNCHRONIZED"),
            "interferometer_medium": data.get("interferometer_medium", "Superconducting Levitated Nanosphere Laser Interferometry"),
            "operating_frequency_ghz": data.get("operating_frequency_ghz", 2.45),
            "strain_sensitivity_h": data.get("strain_sensitivity_h", 1.2e-31),
            "aggregate_beacon_entropy_gbps": data.get("aggregate_beacon_entropy_gbps", 65.0),
            "active_cavity_nodes": data.get("active_cavity_nodes", 16),
            "spacetime_curvature_jitter_rad": data.get("spacetime_curvature_jitter_rad", 4.1e-18),
            "electromagnetic_shielding_penetration_pct": data.get("electromagnetic_shielding_penetration_pct", 100.0),
            "last_beacon_pulse_timestamp": data.get("last_beacon_pulse_timestamp", datetime.now(timezone.utc).isoformat()),
            "interferometer_count": len(data.get("interferometers", [])),
            "recent_events": data.get("beacon_events", [])[-5:],
        }

    def list_interferometers(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("interferometers", [])

    def generate_spacetime_beacon(
        self, node_id: str = "hfgw-node-geneva-cern-01", entropy_bits: int = 4096
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        interferometers = data.get("interferometers", [])
        target = next((i for i in interferometers if i.get("node_id") == node_id), None)
        node_name = target.get("name", node_id) if target else node_id

        event_id = f"HFGW-BCN-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()
        metric_hash = f"0x{uuid.uuid4().hex}{uuid.uuid4().hex}".upper()

        event = {
            "event_id": event_id,
            "node_id": node_id,
            "node_name": node_name,
            "strain_perturbation_h": 1.2e-31,
            "beacon_entropy_bits": entropy_bits,
            "spacetime_metric_hash": metric_hash,
            "timestamp": timestamp,
            "status": "SPACETIME_BEACON_EMITTED",
        }

        data.setdefault("beacon_events", []).append(event)
        data["last_beacon_pulse_timestamp"] = timestamp
        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "node_id": node_id,
            "node_name": node_name,
            "beacon_entropy_bits": entropy_bits,
            "strain_perturbation_h": 1.2e-31,
            "spacetime_metric_hash": metric_hash,
            "status": "SPACETIME_BEACON_EMITTED",
            "timestamp": timestamp,
        }
