import json
import os
from datetime import datetime, timezone
from typing import Dict, Any, List

class HapsSurveillanceDomeService:
    def __init__(self, ledger_path: str = None):
        if ledger_path is None:
            root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
            self.ledger_path = os.path.join(root_dir, "artifacts", "security", "haps_surveillance_ledger.json")
        else:
            self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"HAPS Surveillance ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_dome_posture(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "dome_id": ledger.get("dome_id", "haps-stratosphere-mesh-01"),
            "status": ledger.get("status", "STRATOSPHERIC_PERSISTENT_WATCH_ACTIVE"),
            "operating_altitude_ft": ledger.get("operating_altitude_ft", 65000.0),
            "persistent_station_duration_days": ledger.get("persistent_station_duration_days", 120.0),
            "active_haps_airships": ledger.get("active_haps_airships", 16),
            "optical_laser_crosslinks": ledger.get("optical_laser_crosslinks", 48),
            "sigint_spectrum_coverage_ghz": ledger.get("sigint_spectrum_coverage_ghz", "0.1 - 40.0 GHz Ultra-Wideband"),
            "resolution_ground_gsd_cm": ledger.get("resolution_ground_gsd_cm", 4.5),
            "coverage_aperture_sq_km": ledger.get("coverage_aperture_sq_km", 450000.0),
            "last_tasking_timestamp": ledger.get("last_tasking_timestamp", datetime.now(timezone.utc).isoformat())
        }

    def get_platforms(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("platforms", [])

    def task_haps_orbit(self, platform_id: str = "haps-station-alpha-va", target_corridor: str = "Ashburn Hyperscale East Coast Corridor") -> Dict[str, Any]:
        ledger = self._read_ledger()
        platforms = ledger.get("platforms", [])
        
        target = next((p for p in platforms if p.get("platform_id") == platform_id), None)
        if not target:
            target = platforms[0] if platforms else {"platform_id": platform_id, "callsign": "STRATO-SENTINEL-ALPHA"}

        now_str = datetime.now(timezone.utc).isoformat()
        receipt_id = f"HAPS-TASK-{int(datetime.now(timezone.utc).timestamp())}"
        
        target["status"] = "STATION_KEEPING_OPTIMAL"
        target["station_corridor"] = target_corridor

        record = {
            "receipt_id": receipt_id,
            "platform_id": target.get("platform_id"),
            "target_corridor": target_corridor,
            "sensor_aperture": "40GHz RF SIGINT & Synthetic Aperture Radar",
            "timestamp": now_str,
            "status": "HAPS_ORBIT_RECONNAISSANCE_LOCKED"
        }

        ledger["last_tasking_timestamp"] = now_str
        if "tasking_records" not in ledger:
            ledger["tasking_records"] = []
        ledger["tasking_records"].insert(0, record)
        ledger["tasking_records"] = ledger["tasking_records"][:20]

        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "platform_id": target.get("platform_id"),
            "target_corridor": target_corridor,
            "timestamp": now_str,
            "status": "HAPS_ORBIT_RECONNAISSANCE_LOCKED"
        }

haps_surveillance_dome = HapsSurveillanceDomeService()
