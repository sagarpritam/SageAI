import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/infrastructure/planetary_magnetosphere_ledger.json",
    )
)


class PlanetaryMagnetosphereService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "mesh_id": "planetary-magnetosphere-mesh-01",
                "status": "GEO_MAGNETIC_INDUCTION_STABILIZED",
                "superconductor_material": "Yttrium Barium Copper Oxide (YBCO) High-Tc Tape",
                "orbital_induction_altitude_km": 1250.0,
                "magnetic_dipole_moment_t_m3": 4.8e15,
                "deflected_solar_wind_flux_pct": 98.6,
                "atmospheric_loss_rate_reduction_pct": 99.1,
                "active_superconducting_loop_nodes": 24,
                "stored_magnetic_energy_terajoules": 850.0,
                "cryogenic_cooling_temp_kelvin": 65.0,
                "last_field_modulation_timestamp": datetime.now(timezone.utc).isoformat(),
                "coils": [],
                "modulation_events": [],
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
            "mesh_id": data.get("mesh_id", "planetary-magnetosphere-mesh-01"),
            "status": data.get("status", "GEO_MAGNETIC_INDUCTION_STABILIZED"),
            "superconductor_material": data.get("superconductor_material", "Yttrium Barium Copper Oxide (YBCO) High-Tc Tape"),
            "orbital_induction_altitude_km": data.get("orbital_induction_altitude_km", 1250.0),
            "magnetic_dipole_moment_t_m3": data.get("magnetic_dipole_moment_t_m3", 4.8e15),
            "deflected_solar_wind_flux_pct": data.get("deflected_solar_wind_flux_pct", 98.6),
            "atmospheric_loss_rate_reduction_pct": data.get("atmospheric_loss_rate_reduction_pct", 99.1),
            "active_superconducting_loop_nodes": data.get("active_superconducting_loop_nodes", 24),
            "stored_magnetic_energy_terajoules": data.get("stored_magnetic_energy_terajoules", 850.0),
            "cryogenic_cooling_temp_kelvin": data.get("cryogenic_cooling_temp_kelvin", 65.0),
            "last_field_modulation_timestamp": data.get("last_field_modulation_timestamp", datetime.now(timezone.utc).isoformat()),
            "coils_count": len(data.get("coils", [])),
            "recent_events": data.get("modulation_events", [])[-5:],
        }

    def list_coils(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("coils", [])

    def modulate_field(
        self,
        coil_id: str = "mag-coil-equatorial-alpha-01",
        current_delta: float = 2.5,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        coils = data.get("coils", [])
        target = next((c for c in coils if c.get("coil_id") == coil_id), None)
        coil_name = target.get("name", coil_id) if target else coil_id

        event_id = f"MAG-MOD-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": event_id,
            "coil_id": coil_id,
            "coil_name": coil_name,
            "current_delta_megaamps": current_delta,
            "deflection_boundary_km": 18200.0,
            "solar_wind_pressure_npa": 3.8,
            "status": "MAGNETOSPHERE_FIELD_STABILIZED",
            "timestamp": timestamp,
        }

        data.setdefault("modulation_events", []).append(event)
        data["last_field_modulation_timestamp"] = timestamp
        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "coil_id": coil_id,
            "coil_name": coil_name,
            "current_delta_megaamps": current_delta,
            "deflection_boundary_km": 18200.0,
            "solar_wind_pressure_npa": 3.8,
            "status": "MAGNETOSPHERE_FIELD_STABILIZED",
            "timestamp": timestamp,
        }
