import json
import os
from datetime import datetime, timezone
from typing import Dict, Any, List

class GeothermalDatacenterMeshService:
    def __init__(self, ledger_path: str = None):
        if ledger_path is None:
            root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
            self.ledger_path = os.path.join(root_dir, "artifacts", "infrastructure", "geothermal_datacenter_ledger.json")
        else:
            self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Geothermal Datacenter ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_reactor_telemetry(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "reactor_id": ledger.get("reactor_id", "geotherm-hypercore-iceland-01"),
            "status": ledger.get("status", "SUPERCRITICAL_PHASE_ACTIVE"),
            "thermal_source_depth_km": ledger.get("thermal_source_depth_km", 4.8),
            "borehole_steam_temp_c": ledger.get("borehole_steam_temp_c", 450.0),
            "borehole_pressure_bar": ledger.get("borehole_pressure_bar", 220.5),
            "total_electrical_generation_mw": ledger.get("total_electrical_generation_mw", 250.0),
            "active_compute_load_mw": ledger.get("active_compute_load_mw", 195.0),
            "power_usage_effectiveness_pue": ledger.get("power_usage_effectiveness_pue", 1.028),
            "carbon_footprint_g_co2_per_kwh": ledger.get("carbon_footprint_g_co2_per_kwh", 0.0),
            "binary_cycle_cooling_sink": ledger.get("binary_cycle_cooling_sink", "THERMODYNAMIC_CLOSED_LOOP_PHASE_CHANGE"),
            "seismic_damping_status": ledger.get("seismic_damping_status", "HYDRAULIC_HARMONIC_ABSORBERS_OPTIMAL")
        }

    def get_boreholes(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("boreholes", [])

    def modulate_reactor(self, borehole_id: str = "borehole-iceland-bh01", throttle_pct: float = 100.0) -> Dict[str, Any]:
        ledger = self._read_ledger()
        boreholes = ledger.get("boreholes", [])
        
        target = next((b for b in boreholes if b.get("borehole_id") == borehole_id), None)
        if not target:
            target = boreholes[0] if boreholes else {"borehole_id": borehole_id, "name": "Target Borehole", "turbine_output_mw": 65.0}

        now_str = datetime.now(timezone.utc).isoformat()
        receipt_id = f"GEO-MOD-{int(datetime.now(timezone.utc).timestamp())}"
        
        target["status"] = "CONTINUOUS_SUPERCRITICAL_STREAM"
        gen_mw = round(target.get("turbine_output_mw", 65.0) * (throttle_pct / 100.0), 1)

        record = {
            "receipt_id": receipt_id,
            "borehole_id": target.get("borehole_id"),
            "turbine_throttle_pct": throttle_pct,
            "generator_output_mw": gen_mw,
            "pressure_relief_state": "CLOSED_OPTIMAL",
            "timestamp": now_str,
            "status": "SUPERCRITICAL_MODULATION_APPLIED"
        }

        if "modulation_records" not in ledger:
            ledger["modulation_records"] = []
        ledger["modulation_records"].insert(0, record)
        ledger["modulation_records"] = ledger["modulation_records"][:20]

        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "borehole_id": target.get("borehole_id"),
            "turbine_throttle_pct": throttle_pct,
            "generator_output_mw": gen_mw,
            "timestamp": now_str,
            "status": "SUPERCRITICAL_MODULATION_APPLIED"
        }

geothermal_datacenter_mesh = GeothermalDatacenterMeshService()