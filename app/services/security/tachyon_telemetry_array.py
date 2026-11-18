import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/security/tachyon_telemetry_ledger.json",
    )
)


class TachyonTelemetryService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "array_id": "tachyon-telemetry-array-01",
                "status": "SUPERLUMINAL_TELEMETRY_ENTANGLED",
                "quantum_channel_type": "Tachyonic Phase-Velocity Non-Local Teleportation",
                "effective_propagation_velocity_c": 8500.0,
                "entanglement_fidelity_pct": 99.9998,
                "packet_loss_ratio": 1e-7,
                "active_probe_beacons": 48,
                "deep_space_range_au": 125.0,
                "sub_planckian_jitter_as": 4.2,
                "last_telemetry_verification_timestamp": datetime.now(timezone.utc).isoformat(),
                "nodes": [],
                "telemetry_events": [],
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
            "array_id": data.get("array_id", "tachyon-telemetry-array-01"),
            "status": data.get("status", "SUPERLUMINAL_TELEMETRY_ENTANGLED"),
            "quantum_channel_type": data.get(
                "quantum_channel_type",
                "Tachyonic Phase-Velocity Non-Local Teleportation",
            ),
            "effective_propagation_velocity_c": data.get(
                "effective_propagation_velocity_c", 8500.0
            ),
            "entanglement_fidelity_pct": data.get(
                "entanglement_fidelity_pct", 99.9998
            ),
            "packet_loss_ratio": data.get("packet_loss_ratio", 1e-7),
            "active_probe_beacons": data.get("active_probe_beacons", 48),
            "deep_space_range_au": data.get("deep_space_range_au", 125.0),
            "sub_planckian_jitter_as": data.get("sub_planckian_jitter_as", 4.2),
            "last_telemetry_verification_timestamp": data.get(
                "last_telemetry_verification_timestamp",
                datetime.now(timezone.utc).isoformat(),
            ),
            "nodes_count": len(data.get("nodes", [])),
            "recent_verifications": data.get("telemetry_events", [])[-5:],
        }

    def list_nodes(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("nodes", [])

    def verify_link(
        self,
        node_id: str = "node-voyager-nexus-01",
        packets: int = 65536,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        nodes = data.get("nodes", [])
        matched = next((n for n in nodes if n.get("node_id") == node_id), None)
        node_name = matched.get("name") if matched else "Voyager Nexus Deep Probe"

        verification_id = f"tachyon-ver-{uuid.uuid4().hex[:8]}"
        timestamp = datetime.now(timezone.utc).isoformat()

        receipt = {
            "verification_id": verification_id,
            "node_id": node_id,
            "node_name": node_name,
            "packets_verified": int(packets),
            "latency_picoseconds": 820.0,
            "fidelity_pct": 99.9999,
            "phase_shift_radians": 0.00011,
            "throughput_tbps": 45.0,
            "timestamp": timestamp,
            "status": "TACHYON_LINK_VERIFIED",
            "success": True,
        }

        data["last_telemetry_verification_timestamp"] = timestamp
        if "telemetry_events" not in data:
            data["telemetry_events"] = []
        data["telemetry_events"].append(receipt)
        self._write_ledger(data)
        return receipt
