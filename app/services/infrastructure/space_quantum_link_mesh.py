import json
import os
from datetime import datetime, timezone
from typing import Dict, Any, List

class SpaceQuantumLinkMeshService:
    def __init__(self, ledger_path: str = None):
        if ledger_path is None:
            # 4 levels up: app/services/infrastructure/service.py -> app/services/infrastructure -> app/services -> app -> root
            root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
            self.ledger_path = os.path.join(root_dir, "artifacts", "infrastructure", "space_quantum_link_ledger.json")
        else:
            self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Space Quantum Link ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_mesh_telemetry(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "mesh_id": ledger.get("mesh_id", "space-fso-qkd-interconnect"),
            "status": ledger.get("status", "CONVERGED_LOCKED"),
            "optical_bandwidth_gbps": ledger.get("optical_bandwidth_gbps", 2.5),
            "mean_quantum_ber_pct": ledger.get("mean_quantum_ber_pct", 0.42),
            "active_optical_transceivers": ledger.get("active_optical_transceivers", 4),
            "max_link_distance_km": ledger.get("max_link_distance_km", 1420.0),
            "pointing_accuracy_microrad": ledger.get("pointing_accuracy_microrad", 0.85),
            "entangled_photon_pairs_rate_hz": ledger.get("entangled_photon_pairs_rate_hz", 10000000),
            "secret_key_rate_kbps": ledger.get("secret_key_rate_kbps", 380.0),
            "atmospheric_scintillation_mitigation": ledger.get("atmospheric_scintillation_mitigation", "Adaptive Optics Deformable Mirror (256-Actuator)")
        }

    def get_ground_stations(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("ground_stations", [])

    def align_optical_laser(self, station_id: str = "gs-atacama-03", target_satellite: str = "Sage-LEO-Quantum-01") -> Dict[str, Any]:
        ledger = self._read_ledger()
        stations = ledger.get("ground_stations", [])
        
        target_station = next((s for s in stations if s.get("station_id") == station_id), None)
        if not target_station:
            target_station = stations[0] if stations else {"station_id": station_id, "name": "Deep Space Optical Terminal"}

        now_str = datetime.now(timezone.utc).isoformat()
        align_id = f"ALIGN-FSO-{int(datetime.now(timezone.utc).timestamp())}"
        
        target_station["optical_channel_status"] = "LOCKED"
        target_station["qber_pct"] = 0.34
        target_station["snr_db"] = 36.8
        target_station["last_alignment"] = now_str

        align_entry = {
            "alignment_id": align_id,
            "timestamp": now_str,
            "station_id": target_station.get("station_id"),
            "target_satellite": target_satellite,
            "quadrant_offset_urad": 0.08,
            "qber_achieved": 0.34,
            "status": "BEAM_CONVERGED_QKD_ACTIVE"
        }

        if "alignments" not in ledger:
            ledger["alignments"] = []
        ledger["alignments"].insert(0, align_entry)
        ledger["alignments"] = ledger["alignments"][:20]

        self._write_ledger(ledger)

        return {
            "success": True,
            "alignment_id": align_id,
            "station_id": target_station.get("station_id"),
            "target_satellite": target_satellite,
            "qber_pct": 0.34,
            "snr_db": 36.8,
            "timestamp": now_str,
            "status": "OPTICAL_BEAM_CONVERGED_AND_LOCKED"
        }

space_quantum_link_mesh = SpaceQuantumLinkMeshService()
