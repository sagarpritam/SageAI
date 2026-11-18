import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/infrastructure/geothermal_supercritical_ledger.json",
    )
)


class GeothermalSupercriticalService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "tap_system_id": "supercritical-magma-tap-grid-01",
                "status": "SUPERCRITICAL_THERMAL_TAP_ACTIVE",
                "well_drilling_depth_meters": 5200.0,
                "subsurface_rock_temperature_celsius": 512.0,
                "supercritical_fluid_pressure_bar": 245.0,
                "gross_thermal_power_mwt": 1850.0,
                "net_electrical_output_mw": 740.0,
                "closed_loop_binary_efficiency_pct": 42.8,
                "datacenter_pue": 1.008,
                "active_supercritical_wells": 16,
                "last_thermal_cycle_timestamp": datetime.now(timezone.utc).isoformat(),
                "wells": [],
                "thermal_events": [],
            }
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_telemetry(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "tap_system_id": ledger.get("tap_system_id", "supercritical-magma-tap-grid-01"),
            "status": ledger.get("status", "SUPERCRITICAL_THERMAL_TAP_ACTIVE"),
            "well_drilling_depth_meters": ledger.get("well_drilling_depth_meters", 5200.0),
            "subsurface_rock_temperature_celsius": ledger.get("subsurface_rock_temperature_celsius", 512.0),
            "supercritical_fluid_pressure_bar": ledger.get("supercritical_fluid_pressure_bar", 245.0),
            "gross_thermal_power_mwt": ledger.get("gross_thermal_power_mwt", 1850.0),
            "net_electrical_output_mw": ledger.get("net_electrical_output_mw", 740.0),
            "closed_loop_binary_efficiency_pct": ledger.get("closed_loop_binary_efficiency_pct", 42.8),
            "datacenter_pue": ledger.get("datacenter_pue", 1.008),
            "active_supercritical_wells": ledger.get("active_supercritical_wells", 16),
            "last_thermal_cycle_timestamp": ledger.get("last_thermal_cycle_timestamp"),
        }

    def list_wells(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("wells", [])

    def modulate_turbine(
        self, well_id: str, flow_rate_kg_s: float = 65.0
    ) -> Dict[str, Any]:
        ledger = self._read_ledger()
        wells = ledger.get("wells", [])
        matched = next((w for w in wells if w["well_id"] == well_id), None)
        if not matched:
            target_name = f"Well {well_id}"
        else:
            target_name = matched.get("name", well_id)
            matched["status"] = "SUPERCRITICAL_FLOWING"

        receipt_id = f"GEO-MOD-{uuid.uuid4().hex[:6].upper()}"
        now_iso = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": receipt_id,
            "well_id": well_id,
            "well_name": target_name,
            "flow_rate_kg_s": flow_rate_kg_s,
            "net_power_mw": 740.0,
            "timestamp": now_iso,
            "status": "SUPERCRITICAL_TURBINE_OPTIMIZED",
        }

        if "thermal_events" not in ledger:
            ledger["thermal_events"] = []
        ledger["thermal_events"].append(event)
        ledger["last_thermal_cycle_timestamp"] = now_iso
        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "well_id": well_id,
            "well_name": target_name,
            "flow_rate_kg_s": flow_rate_kg_s,
            "net_power_mw": 740.0,
            "timestamp": now_iso,
            "status": "SUPERCRITICAL_TURBINE_OPTIMIZED",
        }
