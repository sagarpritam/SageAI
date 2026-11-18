import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/infrastructure/hypersonic_waverider_ledger.json",
    )
)


class HypersonicWaveriderService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "hypergrid_id": "hypersonic-waverider-grid-01",
                "status": "SUB_ORBITAL_CORRIDORS_CLEAR",
                "fleet_class": "Trans-Atmospheric Scramjet WaveRider (Mach 14)",
                "cruising_speed_mach": 14.2,
                "service_ceiling_altitude_km": 42.0,
                "max_point_to_point_transit_minutes": 42.5,
                "active_waverider_airframes": 24,
                "daily_payload_capacity_metric_tons": 380.0,
                "thermal_protection_system": "Ultra-High Temperature Zirconium Diboride (ZrB2-SiC)",
                "successful_orbital_reentry_rate_pct": 100.0,
                "last_flight_dispatch_timestamp": datetime.now(timezone.utc).isoformat(),
                "corridors": [],
                "dispatch_events": [],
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
            "hypergrid_id": data.get("hypergrid_id", "hypersonic-waverider-grid-01"),
            "status": data.get("status", "SUB_ORBITAL_CORRIDORS_CLEAR"),
            "fleet_class": data.get("fleet_class", "Trans-Atmospheric Scramjet WaveRider (Mach 14)"),
            "cruising_speed_mach": data.get("cruising_speed_mach", 14.2),
            "service_ceiling_altitude_km": data.get("service_ceiling_altitude_km", 42.0),
            "max_point_to_point_transit_minutes": data.get("max_point_to_point_transit_minutes", 42.5),
            "active_waverider_airframes": data.get("active_waverider_airframes", 24),
            "daily_payload_capacity_metric_tons": data.get("daily_payload_capacity_metric_tons", 380.0),
            "thermal_protection_system": data.get("thermal_protection_system", "Ultra-High Temperature Zirconium Diboride (ZrB2-SiC)"),
            "successful_orbital_reentry_rate_pct": data.get("successful_orbital_reentry_rate_pct", 100.0),
            "last_flight_dispatch_timestamp": data.get("last_flight_dispatch_timestamp", datetime.now(timezone.utc).isoformat()),
            "corridors_count": len(data.get("corridors", [])),
            "recent_events": data.get("dispatch_events", [])[-5:],
        }

    def list_corridors(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("corridors", [])

    def dispatch_flight(
        self,
        corridor_id: str = "waverider-corridor-tokyo-frankfurt-01",
        payload_tons: float = 15.0,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        corridors = data.get("corridors", [])
        target = next((c for c in corridors if c.get("corridor_id") == corridor_id), None)
        corridor_name = target.get("name", corridor_id) if target else corridor_id
        airframe_name = target.get("assigned_airframe", "WaveRider Valkyrie-01") if target else "WaveRider Valkyrie-01"
        flight_time = target.get("flight_time_minutes", 38.5) if target else 38.5

        event_id = f"WAVERIDER-DSP-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": event_id,
            "corridor_id": corridor_id,
            "corridor_name": corridor_name,
            "airframe_name": airframe_name,
            "payload_tons": payload_tons,
            "cargo_manifest": "High-Priority Quantum ASICs & Relativistic Payload",
            "mach_velocity": 14.2,
            "flight_time_minutes": flight_time,
            "timestamp": timestamp,
            "status": "HYPERSONIC_PAYLOAD_DISPATCHED",
        }

        data.setdefault("dispatch_events", []).append(event)
        data["last_flight_dispatch_timestamp"] = timestamp
        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "corridor_id": corridor_id,
            "corridor_name": corridor_name,
            "airframe_name": airframe_name,
            "payload_tons": payload_tons,
            "mach_velocity": 14.2,
            "flight_time_minutes": flight_time,
            "status": "HYPERSONIC_PAYLOAD_DISPATCHED",
            "timestamp": timestamp,
        }
