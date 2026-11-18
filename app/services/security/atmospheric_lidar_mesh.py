import json
import os
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

LEDGER_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "..",
    "..",
    "artifacts",
    "security",
    "atmospheric_lidar_ledger.json",
)


class AtmosphericLidarMeshService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = os.path.abspath(ledger_path)

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Lidar ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_posture(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "system_id": ledger.get("system_id", "lidar-aerosol-compensator-mesh-01"),
            "status": ledger.get("status", "ACTIVE_ATMOSPHERIC_ADAPTIVE_OPTICS_LOCKED"),
            "guide_star_laser_wavelength_nm": ledger.get("guide_star_laser_wavelength_nm", 589.0),
            "optical_turbulence_coherence_r0_cm": ledger.get("optical_turbulence_coherence_r0_cm", 18.4),
            "atmospheric_strehl_ratio": ledger.get("atmospheric_strehl_ratio", 0.912),
            "active_lidar_stations": ledger.get("active_lidar_stations", 14),
            "laser_power_kw": ledger.get("laser_power_kw", 45.0),
            "isoplanatic_angle_arcsec": ledger.get("isoplanatic_angle_arcsec", 4.2),
            "bandwidth_khz": ledger.get("bandwidth_khz", 2.8),
            "last_beam_compensation_timestamp": ledger.get("last_beam_compensation_timestamp"),
        }

    def list_stations(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("stations", [])

    def compensate_beam(
        self, station_id: str, deformable_actuators: int = 4096
    ) -> Dict[str, Any]:
        ledger = self._read_ledger()
        stations = ledger.get("stations", [])
        matched = next((s for s in stations if s["station_id"] == station_id), None)
        if not matched:
            target_station_name = f"Lidar Station {station_id}"
        else:
            target_station_name = matched.get("name", station_id)
            matched["status"] = "BEAM_COMPENSATION_LOCKED"

        receipt_id = f"LIDAR-COMP-{uuid.uuid4().hex[:6].upper()}"
        now_iso = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": receipt_id,
            "station_id": station_id,
            "station_name": target_station_name,
            "deformable_mirror_actuators": deformable_actuators,
            "strehl_improvement_pct": 36.4,
            "timestamp": now_iso,
            "status": "ATMOSPHERIC_TURBULENCE_SUPPRESSED",
        }

        if "compensation_events" not in ledger:
            ledger["compensation_events"] = []
        ledger["compensation_events"].append(event)
        ledger["last_beam_compensation_timestamp"] = now_iso
        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "station_id": station_id,
            "station_name": target_station_name,
            "deformable_actuators": deformable_actuators,
            "timestamp": now_iso,
            "status": "ATMOSPHERIC_TURBULENCE_SUPPRESSED",
        }
