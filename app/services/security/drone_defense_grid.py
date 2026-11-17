import json
import os
from datetime import datetime, timezone
from typing import Dict, Any, List

class DroneDefenseGridService:
    def __init__(self, ledger_path: str = None):
        if ledger_path is None:
            root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
            self.ledger_path = os.path.join(root_dir, "artifacts", "security", "drone_defense_ledger.json")
        else:
            self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Drone Defense ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_defense_posture(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "grid_id": ledger.get("grid_id", "drone-kinetic-rf-grid-01"),
            "status": ledger.get("status", "AIRSPACE_DEFENSE_ACTIVE"),
            "radar_detection_band": ledger.get("radar_detection_band", "X-Band 3D AESA & Passive RF Holography"),
            "total_sensor_turrets": ledger.get("total_sensor_turrets", 32),
            "kinetic_interceptor_drones": ledger.get("kinetic_interceptor_drones", 16),
            "rf_jamming_channels": ledger.get("rf_jamming_channels", 64),
            "airspace_interdiction_rate_pct": ledger.get("airspace_interdiction_rate_pct", 99.97),
            "average_target_lock_latency_ms": ledger.get("average_target_lock_latency_ms", 28.4),
            "gps_spoofing_containment": ledger.get("gps_spoofing_containment", "SUB_METER_GEO_CAGE"),
            "last_interception_timestamp": ledger.get("last_interception_timestamp", datetime.now(timezone.utc).isoformat())
        }

    def get_perimeters(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("perimeters", [])

    def neutralize_drone_target(self, perimeter_id: str = "perim-ashburn-core") -> Dict[str, Any]:
        ledger = self._read_ledger()
        perimeters = ledger.get("perimeters", [])
        
        target = next((p for p in perimeters if p.get("perimeter_id") == perimeter_id), None)
        if not target:
            target = perimeters[0] if perimeters else {"perimeter_id": perimeter_id, "campus_name": "Target Campus"}

        now_str = datetime.now(timezone.utc).isoformat()
        receipt_id = f"DRN-INTCP-{int(datetime.now(timezone.utc).timestamp())}"
        
        target["status"] = "AIRSPACE_LOCKED_SECURE"
        target["threat_level"] = "GREEN_NOMINAL"

        record = {
            "receipt_id": receipt_id,
            "perimeter_id": target.get("perimeter_id"),
            "target_class": "CLASS_2_UAV_SURVEILLANCE",
            "countermeasure_type": "DIRECTED_RF_SPOOF_AND_KINETIC_NET",
            "altitude_m": 115.0,
            "interception_vector": "SAFE_DESCENT_RECOVERY_ZONE_B",
            "timestamp": now_str,
            "status": "TARGET_NEUTRALIZED_SECURE"
        }

        ledger["last_interception_timestamp"] = now_str
        if "interception_records" not in ledger:
            ledger["interception_records"] = []
        ledger["interception_records"].insert(0, record)
        ledger["interception_records"] = ledger["interception_records"][:20]

        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "perimeter_id": target.get("perimeter_id"),
            "target_class": "CLASS_2_UAV_SURVEILLANCE",
            "countermeasure_type": "DIRECTED_RF_SPOOF_AND_KINETIC_NET",
            "timestamp": now_str,
            "status": "TARGET_NEUTRALIZED_SECURE"
        }

drone_defense_grid = DroneDefenseGridService()