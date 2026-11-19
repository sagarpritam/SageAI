import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


class CosmicStringLensService:
    def __init__(self, ledger_path: Optional[Path] = None):
        if ledger_path is None:
            self.ledger_path = (
                Path(__file__).resolve().parent.parent.parent.parent
                / "artifacts"
                / "infrastructure"
                / "cosmic_string_lens_ledger.json"
            )
        else:
            self.ledger_path = Path(ledger_path)

        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not self.ledger_path.exists():
            default_state = {
                "lens_grid_id": "CSLG-TOPOLOGICAL-01",
                "string_tension_gmu": 1.25e-7,
                "deficit_angle_arcsec": 2.15,
                "angular_magnification_factor": 450.0,
                "total_interferometer_baselines": 8,
                "shear_detection_sensitivity_pct": 99.98,
                "active_lensing_nodes": 4,
                "last_calibration_timestamp": datetime.now(timezone.utc).isoformat(),
                "lensing_nodes": [
                    {
                        "node_id": "CSLG-NODE-ALPHA",
                        "node_name": "Great Attractor Relativistic String Node",
                        "conical_deficit_arcsec": 2.18,
                        "magnification_power": 480.0,
                        "angular_resolution_microarcsec": 0.015,
                        "status": "LENSING_COHERENT_ALIGNED",
                    },
                    {
                        "node_id": "CSLG-NODE-BETA",
                        "node_name": "Perseus Cuspidal Loop Array",
                        "conical_deficit_arcsec": 2.12,
                        "magnification_power": 440.0,
                        "angular_resolution_microarcsec": 0.018,
                        "status": "LENSING_COHERENT_ALIGNED",
                    },
                    {
                        "node_id": "CSLG-NODE-GAMMA",
                        "node_name": "Shapley Deep Shear Interferometer",
                        "conical_deficit_arcsec": 2.25,
                        "magnification_power": 510.0,
                        "angular_resolution_microarcsec": 0.012,
                        "status": "LENSING_COHERENT_ALIGNED",
                    },
                    {
                        "node_id": "CSLG-NODE-DELTA",
                        "node_name": "Local Void Deflection Sentry",
                        "conical_deficit_arcsec": 2.05,
                        "magnification_power": 390.0,
                        "angular_resolution_microarcsec": 0.022,
                        "status": "CALIBRATION_SYNCHRONIZED",
                    },
                ],
                "shear_events": [],
            }
            self.ledger_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.ledger_path, "w", encoding="utf-8") as f:
                json.dump(default_state, f, indent=2)

    def _read_ledger(self) -> Dict[str, Any]:
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_lens_telemetry(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "lens_grid_id": data.get("lens_grid_id", "CSLG-TOPOLOGICAL-01"),
            "string_tension_gmu": data.get("string_tension_gmu", 1.25e-7),
            "deficit_angle_arcsec": data.get("deficit_angle_arcsec", 2.15),
            "angular_magnification_factor": data.get("angular_magnification_factor", 450.0),
            "total_interferometer_baselines": data.get("total_interferometer_baselines", 8),
            "shear_detection_sensitivity_pct": data.get("shear_detection_sensitivity_pct", 99.98),
            "active_lensing_nodes": len(data.get("lensing_nodes", [])),
            "last_calibration_timestamp": data.get("last_calibration_timestamp"),
        }

    def get_lensing_nodes(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("lensing_nodes", [])

    def map_spacetime_shear(
        self, node_id: str, target_quasar: str, deflection_arcsec: float
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        nodes = data.get("lensing_nodes", [])
        target_node = next((n for n in nodes if n["node_id"] == node_id), None)

        if not target_node:
            raise ValueError(f"Lensing node {node_id} not found in Cosmic String Lens registry.")

        if deflection_arcsec <= 0:
            raise ValueError("Deflection angle must be greater than 0 arcseconds.")

        target_node["conical_deficit_arcsec"] = round(float(deflection_arcsec), 3)
        target_node["magnification_power"] = round(target_node.get("magnification_power", 450.0) + 15.0, 1)

        timestamp = datetime.now(timezone.utc).isoformat()
        data["last_calibration_timestamp"] = timestamp

        event_id = f"SHR-CSLG-{len(data.get('shear_events', [])) + 801}"
        receipt = {
            "event_id": event_id,
            "node_id": node_id,
            "target_quasar": target_quasar,
            "deflection_arcsec": float(deflection_arcsec),
            "magnification_achieved": target_node["magnification_power"],
            "status": "SHEAR_MAPPED_CONFIRMED",
            "timestamp": timestamp,
        }

        history = data.get("shear_events", [])
        history.append(receipt)
        data["shear_events"] = history[-50:]

        self._write_ledger(data)
        return receipt
