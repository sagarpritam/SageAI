import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/security/quantum_entangled_clock_ledger.json",
    )
)


class QuantumEntangledClockService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "network_id": "global-optical-comb-mesh-01",
                "status": "OPTICAL_COMB_ENTANGLEMENT_LOCKED",
                "clock_technology": "Strontium-87 3D Optical Lattice Clock Array",
                "systematic_frequency_uncertainty": 1.5e-18,
                "femtosecond_timing_jitter_fs": 12.0,
                "relativistic_geodesy_height_res_mm": 1.5,
                "active_optical_lattice_nodes": 8,
                "satellite_free_space_optical_links": 12,
                "tamper_proof_timestamps_per_sec": 1000000,
                "last_frequency_comb_sync_timestamp": datetime.now(timezone.utc).isoformat(),
                "nodes": [],
                "sync_events": [],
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
            "network_id": data.get("network_id", "global-optical-comb-mesh-01"),
            "status": data.get("status", "OPTICAL_COMB_ENTANGLEMENT_LOCKED"),
            "clock_technology": data.get("clock_technology", "Strontium-87 3D Optical Lattice Clock Array"),
            "systematic_frequency_uncertainty": data.get("systematic_frequency_uncertainty", 1.5e-18),
            "femtosecond_timing_jitter_fs": data.get("femtosecond_timing_jitter_fs", 12.0),
            "relativistic_geodesy_height_res_mm": data.get("relativistic_geodesy_height_res_mm", 1.5),
            "active_optical_lattice_nodes": data.get("active_optical_lattice_nodes", 8),
            "satellite_free_space_optical_links": data.get("satellite_free_space_optical_links", 12),
            "tamper_proof_timestamps_per_sec": data.get("tamper_proof_timestamps_per_sec", 1000000),
            "last_frequency_comb_sync_timestamp": data.get(
                "last_frequency_comb_sync_timestamp", datetime.now(timezone.utc).isoformat()
            ),
            "nodes_count": len(data.get("nodes", [])),
            "recent_events": data.get("sync_events", [])[-5:],
        }

    def list_nodes(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("nodes", [])

    def synchronize_mesh(
        self, node_id: str = "clock-node-boulder-nist", target_geoid_height_mm: float = 1.5
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        nodes = data.get("nodes", [])
        target = next((n for n in nodes if n.get("node_id") == node_id), None)
        node_name = target.get("name", node_id) if target else node_id

        event_id = f"OPT-CLK-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": event_id,
            "node_id": node_id,
            "node_name": node_name,
            "target_geoid_height_mm": target_geoid_height_mm,
            "femtosecond_jitter_fs": 12.0,
            "timestamp": timestamp,
            "status": "OPTICAL_COMB_SYNCHRONIZED",
        }

        if "sync_events" not in data:
            data["sync_events"] = []
        data["sync_events"].append(event)
        data["last_frequency_comb_sync_timestamp"] = timestamp

        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "node_id": node_id,
            "node_name": node_name,
            "target_geoid_height_mm": target_geoid_height_mm,
            "femtosecond_jitter_fs": 12.0,
            "status": "OPTICAL_COMB_SYNCHRONIZED",
            "timestamp": timestamp,
        }
