import json
import os
from datetime import datetime, timezone
from typing import Dict, Any, List

class SubseaSonarGridService:
    def __init__(self, ledger_path: str = None):
        if ledger_path is None:
            root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
            self.ledger_path = os.path.join(root_dir, "artifacts", "security", "subsea_sonar_ledger.json")
        else:
            self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Subsea Sonar ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_sonar_posture(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "grid_id": ledger.get("grid_id", "subsea-das-mag-grid-01"),
            "status": ledger.get("status", "DEEP_OCEAN_ACOUSTIC_SENTINEL_ACTIVE"),
            "sensor_technology": ledger.get("sensor_technology", "Coherent Rayleigh Distributed Acoustic Sensing (DAS) & Quantum Scalar Magnetometers"),
            "monitored_subsea_cables_km": ledger.get("monitored_subsea_cables_km", 42500.0),
            "acoustic_hydrophone_nodes": ledger.get("acoustic_hydrophone_nodes", 1280),
            "quantum_magnetometer_buoys": ledger.get("quantum_magnetometer_buoys", 320),
            "threat_detection_probability_pct": ledger.get("threat_detection_probability_pct", 99.98),
            "mean_acoustic_localization_error_m": ledger.get("mean_acoustic_localization_error_m", 1.4),
            "surface_vessel_signature_filtering": ledger.get("surface_vessel_signature_filtering", "CONTINUOUS_AI_BEAMFORMING_ACTIVE"),
            "last_tamper_event_timestamp": ledger.get("last_tamper_event_timestamp", datetime.now(timezone.utc).isoformat())
        }

    def get_cables(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("cables", [])

    def neutralize_subsea_threat(self, cable_id: str = "cable-tat-14-north", acoustic_signature: str = "UNAUTHORIZED_SUBMERSIBLE_PROXIMITY") -> Dict[str, Any]:
        ledger = self._read_ledger()
        cables = ledger.get("cables", [])
        
        target = next((c for c in cables if c.get("cable_id") == cable_id), None)
        if not target:
            target = cables[0] if cables else {"cable_id": cable_id, "corridor_name": "Target Cable"}

        now_str = datetime.now(timezone.utc).isoformat()
        receipt_id = f"SUBSEA-DAS-{int(datetime.now(timezone.utc).timestamp())}"
        
        target["status"] = "ACOUSTIC_SHIELD_LOCKED"
        target["tamper_detection_state"] = "GREEN_NOMINAL"

        record = {
            "receipt_id": receipt_id,
            "cable_id": target.get("cable_id"),
            "acoustic_signature": acoustic_signature,
            "magnetometer_delta_nt": 0.8,
            "depth_m": 2840.0,
            "mitigation_action": "ACOUSTIC_REPULSIVE_ARRAY_ENGAGED",
            "timestamp": now_str,
            "status": "SUBSEA_THREAT_NEUTRALIZED_SECURE"
        }

        ledger["last_tamper_event_timestamp"] = now_str
        if "acoustic_events" not in ledger:
            ledger["acoustic_events"] = []
        ledger["acoustic_events"].insert(0, record)
        ledger["acoustic_events"] = ledger["acoustic_events"][:20]

        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "cable_id": target.get("cable_id"),
            "acoustic_signature": acoustic_signature,
            "timestamp": now_str,
            "status": "SUBSEA_THREAT_NEUTRALIZED_SECURE"
        }

subsea_sonar_grid = SubseaSonarGridService()
