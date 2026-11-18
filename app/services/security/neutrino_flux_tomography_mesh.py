import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/security/neutrino_flux_tomography_ledger.json",
    )
)


class NeutrinoFluxTomographyService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "network_id": "geoneutrino-tomography-array-01",
                "status": "NEUTRINO_MANTLE_INVERSION_ACTIVE",
                "detector_medium": "Ultra-Pure Linear Alkylbenzene Scintillator",
                "total_target_mass_kilotons": 150.0,
                "energy_threshold_mev": 1.8,
                "spatial_resolution_km": 12.5,
                "active_deep_cavern_observatories": 8,
                "detected_geoneutrino_events_per_day": 420.0,
                "subterranean_density_anomalies_mapped": 34,
                "last_tomography_inversion_timestamp": datetime.now(timezone.utc).isoformat(),
                "observatories": [],
                "tomography_events": [],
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
            "network_id": data.get("network_id", "geoneutrino-tomography-array-01"),
            "status": data.get("status", "NEUTRINO_MANTLE_INVERSION_ACTIVE"),
            "detector_medium": data.get("detector_medium", "Ultra-Pure Linear Alkylbenzene Scintillator"),
            "total_target_mass_kilotons": data.get("total_target_mass_kilotons", 150.0),
            "energy_threshold_mev": data.get("energy_threshold_mev", 1.8),
            "spatial_resolution_km": data.get("spatial_resolution_km", 12.5),
            "active_deep_cavern_observatories": data.get("active_deep_cavern_observatories", 8),
            "detected_geoneutrino_events_per_day": data.get("detected_geoneutrino_events_per_day", 420.0),
            "subterranean_density_anomalies_mapped": data.get("subterranean_density_anomalies_mapped", 34),
            "last_tomography_inversion_timestamp": data.get(
                "last_tomography_inversion_timestamp", datetime.now(timezone.utc).isoformat()
            ),
            "observatories_count": len(data.get("observatories", [])),
            "recent_events": data.get("tomography_events", [])[-5:],
        }

    def list_observatories(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("observatories", [])

    def sweep_tomography(
        self, obs_id: str = "neutrino-obs-gran-sasso-01", target_layer: str = "Core-Mantle Boundary D'' Layer"
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        observatories = data.get("observatories", [])
        target = next((o for o in observatories if o.get("obs_id") == obs_id), None)
        obs_name = target.get("name", obs_id) if target else obs_id

        event_id = f"NEU-TOMO-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": event_id,
            "obs_id": obs_id,
            "obs_name": obs_name,
            "target_mantle_layer": target_layer,
            "flux_rate_per_cm2_s": 4.2e6,
            "anomalies_resolved": 3,
            "timestamp": timestamp,
            "status": "MANTLE_DENSITY_INVERSION_COMPLETED",
        }

        if "tomography_events" not in data:
            data["tomography_events"] = []
        data["tomography_events"].append(event)
        data["last_tomography_inversion_timestamp"] = timestamp
        data["subterranean_density_anomalies_mapped"] = data.get("subterranean_density_anomalies_mapped", 34) + 1

        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "obs_id": obs_id,
            "obs_name": obs_name,
            "target_mantle_layer": target_layer,
            "flux_rate_per_cm2_s": 4.2e6,
            "anomalies_resolved": 3,
            "status": "MANTLE_DENSITY_INVERSION_COMPLETED",
            "timestamp": timestamp,
        }
