import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/infrastructure/geothermal_core_ledger.json",
    )
)


class PlanetaryCoreThermoelectricService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "ring_system_id": "geothermal-core-ring-01",
                "status": "MANTLE_THERMOELECTRIC_INDUCTION_ACTIVE",
                "induction_topology": "Superconducting Moho Boundary Seebeck Super-Ring Arrays",
                "operating_depth_km": 35.0,
                "core_heat_flux_temperature_celsius": 2450.0,
                "extracted_thermal_power_terawatts": 45.0,
                "thermoelectric_efficiency_pct": 68.4,
                "active_superconducting_moho_rings": 12,
                "mantle_borehole_cooling_cop": 14.8,
                "baseload_grid_injection_terawatts": 30.78,
                "last_core_harvest_timestamp": datetime.now(timezone.utc).isoformat(),
                "rings": [],
                "harvest_events": [],
            }
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_telemetry(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "ring_system_id": data.get("ring_system_id", "geothermal-core-ring-01"),
            "status": data.get("status", "MANTLE_THERMOELECTRIC_INDUCTION_ACTIVE"),
            "induction_topology": data.get(
                "induction_topology",
                "Superconducting Moho Boundary Seebeck Super-Ring Arrays",
            ),
            "operating_depth_km": data.get("operating_depth_km", 35.0),
            "core_heat_flux_temperature_celsius": data.get(
                "core_heat_flux_temperature_celsius", 2450.0
            ),
            "extracted_thermal_power_terawatts": data.get(
                "extracted_thermal_power_terawatts", 45.0
            ),
            "thermoelectric_efficiency_pct": data.get(
                "thermoelectric_efficiency_pct", 68.4
            ),
            "active_superconducting_moho_rings": data.get(
                "active_superconducting_moho_rings", 12
            ),
            "mantle_borehole_cooling_cop": data.get(
                "mantle_borehole_cooling_cop", 14.8
            ),
            "baseload_grid_injection_terawatts": data.get(
                "baseload_grid_injection_terawatts", 30.78
            ),
            "last_core_harvest_timestamp": data.get(
                "last_core_harvest_timestamp",
                datetime.now(timezone.utc).isoformat(),
            ),
            "rings_count": len(data.get("rings", [])),
            "recent_harvests": data.get("harvest_events", [])[-5:],
        }

    def list_rings(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("rings", [])

    def harvest_core(
        self,
        ring_id: str = "ring-moho-pacific-01",
        extraction_duration_hours: float = 24.0,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        rings = data.get("rings", [])
        matched = next((r for r in rings if r.get("ring_id") == ring_id), None)
        ring_name = (
            matched.get("name") if matched else "Pacific Rim Moho Induction Ring"
        )
        thermal_output = matched.get("thermal_output_terawatts", 12.5) if matched else 12.5

        harvest_id = f"core-harv-{uuid.uuid4().hex[:8]}"
        timestamp = datetime.now(timezone.utc).isoformat()
        energy_harvested = thermal_output * 3600.0 * float(extraction_duration_hours) * 1.5

        receipt = {
            "harvest_id": harvest_id,
            "ring_id": ring_id,
            "ring_name": ring_name,
            "thermal_output_terawatts": thermal_output,
            "extraction_duration_hours": float(extraction_duration_hours),
            "energy_harvested_terajoules": float(energy_harvested),
            "thermal_gradient_celsius_km": 72.0,
            "cooling_cop": 15.2,
            "timestamp": timestamp,
            "status": "CORE_GEOTHERMAL_ENERGY_HARVESTED",
            "success": True,
        }

        data["last_core_harvest_timestamp"] = timestamp
        if "harvest_events" not in data:
            data["harvest_events"] = []
        data["harvest_events"].append(receipt)
        self._write_ledger(data)
        return receipt
