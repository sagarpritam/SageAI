import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/security/gravitational_gradient_radar_ledger.json",
    )
)


class GravitationalGradientRadarService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "system_id": "deep-space-grav-interferometer-01",
                "status": "GRAVITATIONAL_INTERFEROMETRIC_SURVEILLANCE_ACTIVE",
                "interferometer_arm_length_km": 100000.0,
                "strain_sensitivity_h_per_sqrt_hz": 1.2e-21,
                "laser_wavelength_nm": 1064.0,
                "mass_gradient_resolution_eotvos": 0.0014,
                "tracked_stealth_mass_vectors": 64,
                "active_interferometer_constellations": 3,
                "inertial_navigation_drift_arcsec_yr": 0.0004,
                "last_gradient_sweep_timestamp": datetime.now(timezone.utc).isoformat(),
                "apertures": [],
                "gradient_events": [],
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

    def get_posture(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "system_id": data.get("system_id", "deep-space-grav-interferometer-01"),
            "status": data.get("status", "GRAVITATIONAL_INTERFEROMETRIC_SURVEILLANCE_ACTIVE"),
            "interferometer_arm_length_km": data.get("interferometer_arm_length_km", 100000.0),
            "strain_sensitivity_h_per_sqrt_hz": data.get("strain_sensitivity_h_per_sqrt_hz", 1.2e-21),
            "laser_wavelength_nm": data.get("laser_wavelength_nm", 1064.0),
            "mass_gradient_resolution_eotvos": data.get("mass_gradient_resolution_eotvos", 0.0014),
            "tracked_stealth_mass_vectors": data.get("tracked_stealth_mass_vectors", 64),
            "active_interferometer_constellations": data.get("active_interferometer_constellations", 3),
            "inertial_navigation_drift_arcsec_yr": data.get("inertial_navigation_drift_arcsec_yr", 0.0004),
            "last_gradient_sweep_timestamp": data.get(
                "last_gradient_sweep_timestamp", datetime.now(timezone.utc).isoformat()
            ),
            "apertures_count": len(data.get("apertures", [])),
            "recent_events": data.get("gradient_events", [])[-5:],
        }

    def list_apertures(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("apertures", [])

    def sweep_airspace(
        self, aperture_id: str = "grav-sat-lagrange-l1", sector: str = "Cislunar High-Mass Transit Vector"
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        apertures = data.get("apertures", [])
        target = next((a for a in apertures if a.get("aperture_id") == aperture_id), None)
        aperture_name = target.get("name", aperture_id) if target else aperture_id

        event_id = f"GRAV-SWEEP-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": event_id,
            "aperture_id": aperture_id,
            "aperture_name": aperture_name,
            "sector": sector,
            "mass_signatures_resolved": 4,
            "gradient_resolution_eotvos": 0.0014,
            "timestamp": timestamp,
            "status": "GRAVITATIONAL_ANOMALY_RESOLVED",
        }

        if "gradient_events" not in data:
            data["gradient_events"] = []
        data["gradient_events"].append(event)
        data["last_gradient_sweep_timestamp"] = timestamp
        data["tracked_stealth_mass_vectors"] = data.get("tracked_stealth_mass_vectors", 64) + 1

        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "aperture_id": aperture_id,
            "aperture_name": aperture_name,
            "sector": sector,
            "mass_signatures_resolved": 4,
            "gradient_resolution_eotvos": 0.0014,
            "status": "GRAVITATIONAL_ANOMALY_RESOLVED",
            "timestamp": timestamp,
        }
