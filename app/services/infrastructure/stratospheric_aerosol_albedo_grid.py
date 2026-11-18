import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/infrastructure/stratospheric_aerosol_albedo_ledger.json",
    )
)


class StratosphericAerosolAlbedoService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "system_id": "stratospheric-calcite-albedo-01",
                "status": "CALCITE_AEROSOL_DISPERSAL_NOMINAL",
                "aerosol_material": "Sub-Micron Engineered Calcite (CaCO3)",
                "mean_particle_diameter_nm": 280.0,
                "injection_altitude_km": 22.0,
                "radiative_forcing_offset_w_per_m2": -1.45,
                "active_drone_fleets": 16,
                "total_dispersed_calcite_metric_tons": 18400.0,
                "ozone_depletion_potential": 0.0,
                "global_albedo_delta_pct": 0.024,
                "last_dispersal_cycle_timestamp": datetime.now(timezone.utc).isoformat(),
                "fleets": [],
                "dispersal_events": [],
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
            "system_id": data.get("system_id", "stratospheric-calcite-albedo-01"),
            "status": data.get("status", "CALCITE_AEROSOL_DISPERSAL_NOMINAL"),
            "aerosol_material": data.get("aerosol_material", "Sub-Micron Engineered Calcite (CaCO3)"),
            "mean_particle_diameter_nm": data.get("mean_particle_diameter_nm", 280.0),
            "injection_altitude_km": data.get("injection_altitude_km", 22.0),
            "radiative_forcing_offset_w_per_m2": data.get("radiative_forcing_offset_w_per_m2", -1.45),
            "active_drone_fleets": data.get("active_drone_fleets", 16),
            "total_dispersed_calcite_metric_tons": data.get("total_dispersed_calcite_metric_tons", 18400.0),
            "ozone_depletion_potential": data.get("ozone_depletion_potential", 0.0),
            "global_albedo_delta_pct": data.get("global_albedo_delta_pct", 0.024),
            "last_dispersal_cycle_timestamp": data.get(
                "last_dispersal_cycle_timestamp", datetime.now(timezone.utc).isoformat()
            ),
            "fleets_count": len(data.get("fleets", [])),
            "recent_events": data.get("dispersal_events", [])[-5:],
        }

    def list_fleets(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("fleets", [])

    def disperse_aerosol(
        self, fleet_id: str = "aerosol-fleet-equatorial-01", tons: float = 120.0
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        fleets = data.get("fleets", [])
        target = next((f for f in fleets if f.get("fleet_id") == fleet_id), None)
        fleet_name = target.get("name", fleet_id) if target else fleet_id

        event_id = f"ALBEDO-DISP-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": event_id,
            "fleet_id": fleet_id,
            "fleet_name": fleet_name,
            "dispersed_calcite_tons": tons,
            "forcing_reduction_mw_per_m2": 1450.0,
            "timestamp": timestamp,
            "status": "ALBEDO_MODIFICATION_DISPERSED",
        }

        if "dispersal_events" not in data:
            data["dispersal_events"] = []
        data["dispersal_events"].append(event)
        data["last_dispersal_cycle_timestamp"] = timestamp
        data["total_dispersed_calcite_metric_tons"] = (
            data.get("total_dispersed_calcite_metric_tons", 18400.0) + tons
        )

        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "fleet_id": fleet_id,
            "fleet_name": fleet_name,
            "dispersed_calcite_tons": tons,
            "forcing_reduction_mw_per_m2": 1450.0,
            "status": "ALBEDO_MODIFICATION_DISPERSED",
            "timestamp": timestamp,
        }
