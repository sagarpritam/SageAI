import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/infrastructure/laser_thermal_propulsion_ledger.json",
    )
)


class LaserThermalPropulsionService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "propulsion_highway_id": "laser-thermal-propulsion-highway-01",
                "status": "BEAM_POWERED_ORBITAL_LAUNCH_ACTIVE",
                "laser_technology": "Phased Fiber Array Coherent Beam Combination (CBC)",
                "operating_wavelength_microns": 1.064,
                "aggregate_beamed_power_gigawatts": 8.5,
                "launcher_specific_impulse_seconds": 1250.0,
                "payload_to_leo_cost_usd_per_kg": 45.0,
                "active_ground_phased_arrays": 16,
                "adaptive_optics_strehl_ratio": 0.94,
                "daily_orbital_launch_capacity_metric_tons": 520.0,
                "last_beam_launch_timestamp": datetime.now(timezone.utc).isoformat(),
                "arrays": [],
                "beam_events": [],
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

    def get_telemetry(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "propulsion_highway_id": data.get("propulsion_highway_id", "laser-thermal-propulsion-highway-01"),
            "status": data.get("status", "BEAM_POWERED_ORBITAL_LAUNCH_ACTIVE"),
            "laser_technology": data.get("laser_technology", "Phased Fiber Array Coherent Beam Combination (CBC)"),
            "operating_wavelength_microns": data.get("operating_wavelength_microns", 1.064),
            "aggregate_beamed_power_gigawatts": data.get("aggregate_beamed_power_gigawatts", 8.5),
            "launcher_specific_impulse_seconds": data.get("launcher_specific_impulse_seconds", 1250.0),
            "payload_to_leo_cost_usd_per_kg": data.get("payload_to_leo_cost_usd_per_kg", 45.0),
            "active_ground_phased_arrays": data.get("active_ground_phased_arrays", 16),
            "adaptive_optics_strehl_ratio": data.get("adaptive_optics_strehl_ratio", 0.94),
            "daily_orbital_launch_capacity_metric_tons": data.get("daily_orbital_launch_capacity_metric_tons", 520.0),
            "last_beam_launch_timestamp": data.get("last_beam_launch_timestamp", datetime.now(timezone.utc).isoformat()),
            "arrays_count": len(data.get("arrays", [])),
            "recent_events": data.get("beam_events", [])[-5:],
        }

    def list_arrays(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("arrays", [])

    def beam_propulsion(
        self,
        array_id: str = "laser-array-atacama-01",
        payload_tons: float = 22.5,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        arrays = data.get("arrays", [])
        target = next((a for a in arrays if a.get("array_id") == array_id), None)
        array_name = target.get("name", array_id) if target else array_id
        beamed_gw = target.get("beamed_power_gw", 3.2) if target else 3.2

        event_id = f"BEAM-PROP-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": event_id,
            "array_id": array_id,
            "array_name": array_name,
            "vehicle_id": "ThermalRocket-Hyperion-12",
            "payload_metric_tons": payload_tons,
            "beamed_power_gw": beamed_gw,
            "burn_duration_seconds": 380.0,
            "target_orbit_altitude_km": 400.0,
            "status": "ORBITAL_INSERTION_SUCCESSFUL",
            "timestamp": timestamp,
        }

        data.setdefault("beam_events", []).append(event)
        data["last_beam_launch_timestamp"] = timestamp
        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "array_id": array_id,
            "array_name": array_name,
            "payload_metric_tons": payload_tons,
            "beamed_power_gw": beamed_gw,
            "specific_impulse_s": 1250.0,
            "status": "ORBITAL_INSERTION_SUCCESSFUL",
            "timestamp": timestamp,
        }
