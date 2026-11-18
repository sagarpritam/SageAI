import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/infrastructure/shkadov_thruster_ledger.json",
    )
)


class ShkadovStellarThrusterService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "thruster_system_id": "shkadov-thruster-sol-01",
                "status": "STELLAR_PROPULSION_THRUST_LOCKED",
                "megastructure_architecture": "Heliocentric Statite Parabolic Solar Radiation Pressure Mirror Mesh",
                "heliocentric_orbital_radius_au": 0.45,
                "active_reflector_surface_km2": 1.2e9,
                "net_directional_thrust_newtons": 1.85e9,
                "solar_luminosity_intercept_pct": 3.85,
                "star_system_delta_v_per_megayear_km_s": 42.5,
                "active_statite_mirror_arrays": 16,
                "last_thrust_modulation_timestamp": datetime.now(timezone.utc).isoformat(),
                "mirrors": [],
                "modulation_events": [],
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
            "thruster_system_id": data.get("thruster_system_id", "shkadov-thruster-sol-01"),
            "status": data.get("status", "STELLAR_PROPULSION_THRUST_LOCKED"),
            "megastructure_architecture": data.get(
                "megastructure_architecture",
                "Heliocentric Statite Parabolic Solar Radiation Pressure Mirror Mesh",
            ),
            "heliocentric_orbital_radius_au": data.get("heliocentric_orbital_radius_au", 0.45),
            "active_reflector_surface_km2": data.get("active_reflector_surface_km2", 1.2e9),
            "net_directional_thrust_newtons": data.get("net_directional_thrust_newtons", 1.85e9),
            "solar_luminosity_intercept_pct": data.get("solar_luminosity_intercept_pct", 3.85),
            "star_system_delta_v_per_megayear_km_s": data.get("star_system_delta_v_per_megayear_km_s", 42.5),
            "active_statite_mirror_arrays": data.get("active_statite_mirror_arrays", 16),
            "last_thrust_modulation_timestamp": data.get(
                "last_thrust_modulation_timestamp",
                datetime.now(timezone.utc).isoformat(),
            ),
            "mirrors_count": len(data.get("mirrors", [])),
            "recent_modulations": data.get("modulation_events", [])[-5:],
        }

    def list_mirrors(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("mirrors", [])

    def modulate_thrust(
        self,
        mirror_id: str = "mirror-helios-north-01",
        duration_hours: float = 72.0,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        mirrors = data.get("mirrors", [])
        matched = next((m for m in mirrors if m.get("mirror_id") == mirror_id), None)
        mirror_name = matched.get("name") if matched else "North Solar Polar Statite Reflector"
        thrust_mn = matched.get("radiation_thrust_mn", 462.5) if matched else 462.5

        modulation_id = f"shkadov-mod-{uuid.uuid4().hex[:8]}"
        timestamp = datetime.now(timezone.utc).isoformat()
        impulse_newton_seconds = thrust_mn * 1000000.0 * float(duration_hours) * 3600.0

        receipt = {
            "modulation_id": modulation_id,
            "mirror_id": mirror_id,
            "mirror_name": mirror_name,
            "duration_hours": float(duration_hours),
            "thrust_output_meganewtons": float(thrust_mn),
            "total_impulse_newton_seconds": float(impulse_newton_seconds),
            "albedo_efficiency_pct": 99.98,
            "trajectory_vector_arcsec": 0.042,
            "timestamp": timestamp,
            "status": "STELLAR_THRUST_VECTOR_MODULATED",
            "success": True,
        }

        data["last_thrust_modulation_timestamp"] = timestamp
        if "modulation_events" not in data:
            data["modulation_events"] = []
        data["modulation_events"].append(receipt)
        self._write_ledger(data)
        return receipt
