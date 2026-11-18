import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/security/warp_perimeter_ledger.json",
    )
)


class WarpMetricPerimeterService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "perimeter_id": "warp-perimeter-guard-01",
                "status": "METRIC_DISTORTION_DETECTION_ACTIVE",
                "sensor_architecture": "Alcubierre Negative Energy Tensor Curvature Interferometer Mesh",
                "spatial_curvature_resolution_planck": 1.2e-35,
                "negative_energy_density_threshold_j_m3": -1e-12,
                "active_graviton_interferometers": 64,
                "perimeter_radius_km": 850000.0,
                "cloaked_singularity_detection_ratio": 0.9994,
                "metric_strain_sensitivity_h": 1.4e-23,
                "last_distortion_scan_timestamp": datetime.now(timezone.utc).isoformat(),
                "sensors": [],
                "distortion_events": [],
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
            "perimeter_id": data.get("perimeter_id", "warp-perimeter-guard-01"),
            "status": data.get("status", "METRIC_DISTORTION_DETECTION_ACTIVE"),
            "sensor_architecture": data.get(
                "sensor_architecture",
                "Alcubierre Negative Energy Tensor Curvature Interferometer Mesh",
            ),
            "spatial_curvature_resolution_planck": data.get(
                "spatial_curvature_resolution_planck", 1.2e-35
            ),
            "negative_energy_density_threshold_j_m3": data.get(
                "negative_energy_density_threshold_j_m3", -1e-12
            ),
            "active_graviton_interferometers": data.get(
                "active_graviton_interferometers", 64
            ),
            "perimeter_radius_km": data.get("perimeter_radius_km", 850000.0),
            "cloaked_singularity_detection_ratio": data.get(
                "cloaked_singularity_detection_ratio", 0.9994
            ),
            "metric_strain_sensitivity_h": data.get(
                "metric_strain_sensitivity_h", 1.4e-23
            ),
            "last_distortion_scan_timestamp": data.get(
                "last_distortion_scan_timestamp",
                datetime.now(timezone.utc).isoformat(),
            ),
            "sensors_count": len(data.get("sensors", [])),
            "recent_scans": data.get("distortion_events", [])[-5:],
        }

    def list_sensors(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("sensors", [])

    def scan_distortion(
        self,
        sensor_id: str = "sensor-lagrange-l1-01",
        target_radius_km: float = 750000.0,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        sensors = data.get("sensors", [])
        matched = next((s for s in sensors if s.get("sensor_id") == sensor_id), None)
        sensor_name = (
            matched.get("name") if matched else "L1 Sol-Earth Graviton Interferometer"
        )

        scan_id = f"warp-scan-{uuid.uuid4().hex[:8]}"
        timestamp = datetime.now(timezone.utc).isoformat()

        receipt = {
            "scan_id": scan_id,
            "sensor_id": sensor_id,
            "sensor_name": sensor_name,
            "target_radius_km": float(target_radius_km),
            "metric_gradient_c2_m": 3.4e-18,
            "negative_energy_density_j_m3": -2.85e-13,
            "detected_warp_factor": 1.04,
            "curvature_strain_h": 1.35e-23,
            "anomaly_confidence_pct": 99.98,
            "timestamp": timestamp,
            "status": "WARP_METRIC_DISTORTION_SCANNED",
            "success": True,
        }

        data["last_distortion_scan_timestamp"] = timestamp
        if "distortion_events" not in data:
            data["distortion_events"] = []
        data["distortion_events"].append(receipt)
        self._write_ledger(data)
        return receipt
