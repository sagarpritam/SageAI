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
    "infrastructure",
    "space_solar_rectenna_ledger.json",
)


class SpaceSolarRectennaGridService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = os.path.abspath(ledger_path)

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Space solar rectenna ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_telemetry(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "grid_id": ledger.get("grid_id", "sbsp-microwave-rectenna-mesh-01"),
            "status": ledger.get("status", "GEOSTATIONARY_MICROWAVE_DOWNLINK_LOCKED"),
            "orbital_solar_capacity_gw": ledger.get("orbital_solar_capacity_gw", 12.5),
            "downlink_frequency_ghz": ledger.get("downlink_frequency_ghz", 5.8),
            "phased_array_aperture_km": ledger.get("phased_array_aperture_km", 1.2),
            "rectenna_ground_conversion_efficiency_pct": ledger.get("rectenna_ground_conversion_efficiency_pct", 84.6),
            "atmospheric_penetration_loss_pct": ledger.get("atmospheric_penetration_loss_pct", 1.8),
            "delivered_terrestrial_power_gw": ledger.get("delivered_terrestrial_power_gw", 10.2),
            "active_rectenna_farms": ledger.get("active_rectenna_farms", 8),
            "last_beam_steering_timestamp": ledger.get("last_beam_steering_timestamp"),
        }

    def list_arrays(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("arrays", [])

    def steer_beam(
        self, array_id: str, phase_shift_deg: float = 14.8
    ) -> Dict[str, Any]:
        ledger = self._read_ledger()
        arrays = ledger.get("arrays", [])
        matched = next((a for a in arrays if a["array_id"] == array_id), None)
        if not matched:
            target_name = f"Rectenna Farm {array_id}"
            output_gw = 2.95
        else:
            target_name = matched.get("name", array_id)
            output_gw = matched.get("current_output_gw", 2.95)
            matched["status"] = "BEAM_LOCKED_NOMINAL"

        receipt_id = f"SBSP-STEER-{uuid.uuid4().hex[:6].upper()}"
        now_iso = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": receipt_id,
            "array_id": array_id,
            "array_name": target_name,
            "phased_array_phase_shift_deg": phase_shift_deg,
            "power_delivered_gw": output_gw,
            "timestamp": now_iso,
            "status": "MICROWAVE_BEAM_VECTOR_OPTIMIZED",
        }

        if "beam_events" not in ledger:
            ledger["beam_events"] = []
        ledger["beam_events"].append(event)
        ledger["last_beam_steering_timestamp"] = now_iso
        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "array_id": array_id,
            "array_name": target_name,
            "phase_shift_deg": phase_shift_deg,
            "power_delivered_gw": output_gw,
            "timestamp": now_iso,
            "status": "MICROWAVE_BEAM_VECTOR_OPTIMIZED",
        }
