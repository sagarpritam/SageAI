import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/infrastructure/orbital_space_elevator_ledger.json",
    )
)


class OrbitalSpaceElevatorService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "tether_system_id": "equatorial-cnt-space-elevator-01",
                "status": "TETHER_DYNAMIC_TENSION_STABLE",
                "tether_length_km": 36000.0,
                "material_composition": "Continuous Carbon Nanotube / Boron Nitride Nanoribbon",
                "tensile_strength_gigapascals": 130.0,
                "payload_capacity_tons_per_day": 500.0,
                "climber_cruise_speed_kmh": 450.0,
                "geostationary_counterweight_mass_kt": 1500.0,
                "cost_reduction_over_rocketry_pct": 99.2,
                "active_climber_carriages": 6,
                "last_transit_hoist_timestamp": datetime.now(timezone.utc).isoformat(),
                "climbers": [],
                "hoist_events": [],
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
            "tether_system_id": data.get("tether_system_id", "equatorial-cnt-space-elevator-01"),
            "status": data.get("status", "TETHER_DYNAMIC_TENSION_STABLE"),
            "tether_length_km": data.get("tether_length_km", 36000.0),
            "material_composition": data.get(
                "material_composition", "Continuous Carbon Nanotube / Boron Nitride Nanoribbon"
            ),
            "tensile_strength_gigapascals": data.get("tensile_strength_gigapascals", 130.0),
            "payload_capacity_tons_per_day": data.get("payload_capacity_tons_per_day", 500.0),
            "climber_cruise_speed_kmh": data.get("climber_cruise_speed_kmh", 450.0),
            "geostationary_counterweight_mass_kt": data.get("geostationary_counterweight_mass_kt", 1500.0),
            "cost_reduction_over_rocketry_pct": data.get("cost_reduction_over_rocketry_pct", 99.2),
            "active_climber_carriages": data.get("active_climber_carriages", 6),
            "last_transit_hoist_timestamp": data.get(
                "last_transit_hoist_timestamp", datetime.now(timezone.utc).isoformat()
            ),
            "climbers_count": len(data.get("climbers", [])),
            "recent_events": data.get("hoist_events", [])[-5:],
        }

    def list_climbers(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("climbers", [])

    def hoist_payload(
        self,
        climber_id: str = "climber-maglev-hyperion-01",
        payload_tons: float = 85.0,
        destination: str = "Geostationary Apex Anchor (35,786 km)",
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        climbers = data.get("climbers", [])
        target = next((c for c in climbers if c.get("climber_id") == climber_id), None)
        climber_name = target.get("name", climber_id) if target else climber_id

        event_id = f"ELEV-HOIST-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": event_id,
            "climber_id": climber_id,
            "climber_name": climber_name,
            "payload_metric_tons": payload_tons,
            "orbital_destination": destination,
            "transit_efficiency_pct": 99.2,
            "timestamp": timestamp,
            "status": "ORBITAL_PAYLOAD_HOISTED",
        }

        if "hoist_events" not in data:
            data["hoist_events"] = []
        data["hoist_events"].append(event)
        data["last_transit_hoist_timestamp"] = timestamp

        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "climber_id": climber_id,
            "climber_name": climber_name,
            "payload_metric_tons": payload_tons,
            "orbital_destination": destination,
            "transit_efficiency_pct": 99.2,
            "status": "ORBITAL_PAYLOAD_HOISTED",
            "timestamp": timestamp,
        }
