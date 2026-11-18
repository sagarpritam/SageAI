import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/infrastructure/micro_hydro_pumped_storage_ledger.json",
    )
)


class MicroHydroPumpedStorageService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "grid_system_id": "subterranean-phes-hypergrid-01",
                "status": "CLOSED_LOOP_PHES_DISPATCH_ACTIVE",
                "total_installed_capacity_mw": 1200.0,
                "stored_energy_gwh": 9.6,
                "hydraulic_head_meters": 1200.0,
                "round_trip_efficiency_pct": 84.5,
                "response_time_milliseconds": 45.0,
                "active_subterranean_caverns": 12,
                "datacenter_transient_buffer_pct": 99.99,
                "datacenter_pue": 1.005,
                "last_pumping_cycle_timestamp": datetime.now(timezone.utc).isoformat(),
                "facilities": [],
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
            "grid_system_id": data.get("grid_system_id", "subterranean-phes-hypergrid-01"),
            "status": data.get("status", "CLOSED_LOOP_PHES_DISPATCH_ACTIVE"),
            "total_installed_capacity_mw": data.get("total_installed_capacity_mw", 1200.0),
            "stored_energy_gwh": data.get("stored_energy_gwh", 9.6),
            "hydraulic_head_meters": data.get("hydraulic_head_meters", 1200.0),
            "round_trip_efficiency_pct": data.get("round_trip_efficiency_pct", 84.5),
            "response_time_milliseconds": data.get("response_time_milliseconds", 45.0),
            "active_subterranean_caverns": data.get("active_subterranean_caverns", 12),
            "datacenter_transient_buffer_pct": data.get("datacenter_transient_buffer_pct", 99.99),
            "datacenter_pue": data.get("datacenter_pue", 1.005),
            "last_pumping_cycle_timestamp": data.get(
                "last_pumping_cycle_timestamp", datetime.now(timezone.utc).isoformat()
            ),
            "facilities_count": len(data.get("facilities", [])),
            "recent_events": data.get("dispatch_events", [])[-5:],
        }

    def list_facilities(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("facilities", [])

    def dispatch_power(
        self, facility_id: str = "phes-cavern-norway-01", dispatch_mw: float = 300.0
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        facilities = data.get("facilities", [])
        target = next((f for f in facilities if f.get("facility_id") == facility_id), None)
        facility_name = target.get("name", facility_id) if target else facility_id

        event_id = f"PHES-DISP-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": event_id,
            "facility_id": facility_id,
            "facility_name": facility_name,
            "dispatch_mw": dispatch_mw,
            "response_time_ms": 45.0,
            "timestamp": timestamp,
            "status": "PHES_TRANSIENT_POWER_DISPATCHED",
        }

        if "dispatch_events" not in data:
            data["dispatch_events"] = []
        data["dispatch_events"].append(event)
        data["last_pumping_cycle_timestamp"] = timestamp

        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "facility_id": facility_id,
            "facility_name": facility_name,
            "dispatch_mw": dispatch_mw,
            "response_time_ms": 45.0,
            "status": "PHES_TRANSIENT_POWER_DISPATCHED",
            "timestamp": timestamp,
        }
