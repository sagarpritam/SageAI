import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/infrastructure/oneill_cylinder_ledger.json",
    )
)


class ONeillCylinderBiomeService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "biome_system_id": "oneill-cylinder-biome-01",
                "status": "CENTRIFUGAL_BIOME_STABILIZED",
                "habitat_architecture": "Twin Counter-Rotating O'Neill Island Three Cylinders",
                "cylinder_length_km": 32.0,
                "cylinder_radius_km": 4.0,
                "centrifugal_gravity_g": 1.002,
                "atmospheric_pressure_kpa": 101.3,
                "biome_vegetation_coverage_pct": 68.5,
                "mhd_precipitation_cycle_hours": 24.0,
                "nitrogen_buffer_reserve_tons": 450000.0,
                "radiation_shadow_attenuation_db": 72.8,
                "last_atmospheric_cycle_timestamp": datetime.now(timezone.utc).isoformat(),
                "habitats": [],
                "atmospheric_events": [],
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
            "biome_system_id": data.get("biome_system_id", "oneill-cylinder-biome-01"),
            "status": data.get("status", "CENTRIFUGAL_BIOME_STABILIZED"),
            "habitat_architecture": data.get(
                "habitat_architecture",
                "Twin Counter-Rotating O'Neill Island Three Cylinders",
            ),
            "cylinder_length_km": data.get("cylinder_length_km", 32.0),
            "cylinder_radius_km": data.get("cylinder_radius_km", 4.0),
            "centrifugal_gravity_g": data.get("centrifugal_gravity_g", 1.002),
            "atmospheric_pressure_kpa": data.get("atmospheric_pressure_kpa", 101.3),
            "biome_vegetation_coverage_pct": data.get(
                "biome_vegetation_coverage_pct", 68.5
            ),
            "mhd_precipitation_cycle_hours": data.get(
                "mhd_precipitation_cycle_hours", 24.0
            ),
            "nitrogen_buffer_reserve_tons": data.get(
                "nitrogen_buffer_reserve_tons", 450000.0
            ),
            "radiation_shadow_attenuation_db": data.get(
                "radiation_shadow_attenuation_db", 72.8
            ),
            "last_atmospheric_cycle_timestamp": data.get(
                "last_atmospheric_cycle_timestamp",
                datetime.now(timezone.utc).isoformat(),
            ),
            "habitats_count": len(data.get("habitats", [])),
            "recent_cycles": data.get("atmospheric_events", [])[-5:],
        }

    def list_habitats(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("habitats", [])

    def cycle_atmosphere(
        self,
        habitat_id: str = "oneill-habitat-alpha-01",
        target_humidity_pct: float = 50.0,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        habitats = data.get("habitats", [])
        matched = next(
            (h for h in habitats if h.get("habitat_id") == habitat_id), None
        )
        habitat_name = (
            matched.get("name") if matched else "Cylinder Alpha: Arcadia Valley"
        )

        cycle_id = f"biome-cycle-{uuid.uuid4().hex[:8]}"
        timestamp = datetime.now(timezone.utc).isoformat()

        receipt = {
            "cycle_id": cycle_id,
            "habitat_id": habitat_id,
            "habitat_name": habitat_name,
            "target_humidity_pct": float(target_humidity_pct),
            "precipitation_volume_m3": 138000.0,
            "mhd_plasma_scrubbing_efficiency_pct": 99.88,
            "nitrogen_refreshed_tons": 480.0,
            "timestamp": timestamp,
            "status": "BIOME_ATMOSPHERE_CYCLED",
            "success": True,
        }

        data["last_atmospheric_cycle_timestamp"] = timestamp
        if "atmospheric_events" not in data:
            data["atmospheric_events"] = []
        data["atmospheric_events"].append(receipt)
        self._write_ledger(data)
        return receipt
