import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/security/muon_tomography_ledger.json",
    )
)


class MuonTomographyService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "network_id": "muon-tomography-network-01",
                "status": "INELASTIC_MUON_SCATTERING_ACTIVE",
                "accelerator_topology": "Relativistic Tera-Electronvolt Storage Ring Collider Arrays",
                "muon_beam_energy_gev": 1500.0,
                "flux_intensity_muons_per_cm2_sec": 42000000.0,
                "spatial_resolution_femtometers": 0.85,
                "scanned_mantle_depth_km": 42.5,
                "active_detector_clusters": 36,
                "tomographic_snr_db": 91.4,
                "last_mantle_scan_timestamp": datetime.now(timezone.utc).isoformat(),
                "detectors": [],
                "scan_events": [],
            }
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_posture(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "network_id": data.get("network_id", "muon-tomography-network-01"),
            "status": data.get("status", "INELASTIC_MUON_SCATTERING_ACTIVE"),
            "accelerator_topology": data.get(
                "accelerator_topology",
                "Relativistic Tera-Electronvolt Storage Ring Collider Arrays",
            ),
            "muon_beam_energy_gev": data.get("muon_beam_energy_gev", 1500.0),
            "flux_intensity_muons_per_cm2_sec": data.get(
                "flux_intensity_muons_per_cm2_sec", 42000000.0
            ),
            "spatial_resolution_femtometers": data.get(
                "spatial_resolution_femtometers", 0.85
            ),
            "scanned_mantle_depth_km": data.get("scanned_mantle_depth_km", 42.5),
            "active_detector_clusters": data.get("active_detector_clusters", 36),
            "tomographic_snr_db": data.get("tomographic_snr_db", 91.4),
            "last_mantle_scan_timestamp": data.get(
                "last_mantle_scan_timestamp", datetime.now(timezone.utc).isoformat()
            ),
            "detectors_count": len(data.get("detectors", [])),
            "recent_scans": data.get("scan_events", [])[-5:],
        }

    def list_detectors(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("detectors", [])

    def scan_mantle(
        self,
        detector_id: str = "detector-cerro-tololo-01",
        depth_km: float = 38.5,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        detectors = data.get("detectors", [])
        matched = next(
            (d for d in detectors if d.get("detector_id") == detector_id), None
        )
        detector_name = matched.get("name") if matched else "Cerro Tololo Sub-Surface Array"
        beam_energy = matched.get("beam_energy_gev", 1500.0) if matched else 1500.0

        scan_id = f"muon-scan-{uuid.uuid4().hex[:8]}"
        timestamp = datetime.now(timezone.utc).isoformat()

        receipt = {
            "scan_id": scan_id,
            "detector_id": detector_id,
            "detector_name": detector_name,
            "target_depth_km": float(depth_km),
            "beam_energy_gev": beam_energy,
            "scattering_angle_milliradians": 2.38,
            "density_anomaly_sigma": 6.8,
            "cavity_volume_m3": 520000.0,
            "spatial_resolution_fm": 0.84,
            "timestamp": timestamp,
            "status": "MUON_MANTLE_SCANNED",
            "success": True,
        }

        data["scanned_mantle_depth_km"] = max(
            data.get("scanned_mantle_depth_km", 42.5), float(depth_km)
        )
        data["last_mantle_scan_timestamp"] = timestamp
        if "scan_events" not in data:
            data["scan_events"] = []
        data["scan_events"].append(receipt)
        self._write_ledger(data)
        return receipt
