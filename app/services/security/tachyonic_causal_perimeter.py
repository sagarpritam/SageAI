import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


class TachyonicCausalPerimeterService:
    def __init__(self, ledger_path: Optional[Path] = None):
        if ledger_path is None:
            self.ledger_path = (
                Path(__file__).resolve().parent.parent.parent.parent
                / "artifacts"
                / "security"
                / "tachyonic_causal_perimeter_ledger.json"
            )
        else:
            self.ledger_path = Path(ledger_path)

        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not self.ledger_path.exists():
            default_state = {
                "perimeter_id": "TCP-MILKYWAY-CORE-SEC",
                "causal_consistency_index_pct": 99.9998,
                "superluminal_detection_latency_ps": 0.014,
                "active_detector_arrays": 4,
                "monitored_ctc_hotspots": 12,
                "chronoclasm_dampening_readiness_pct": 99.96,
                "last_incident_timestamp": datetime.now(timezone.utc).isoformat(),
                "detector_arrays": [
                    {
                        "array_id": "TCP-SGR-01",
                        "array_name": "Ergosphere Causal Horizon Sentry",
                        "sector": "Galactic Core Sector 0",
                        "sterile_neutrino_flux_gev": 4200000.0,
                        "causal_drift_femtosec": 0.002,
                        "status": "SECURE_NOMINAL",
                    },
                    {
                        "array_id": "TCP-CYG-02",
                        "array_name": "Cygnus Rift Phase Interceptor",
                        "sector": "Cygnus Arm Sector 3",
                        "sterile_neutrino_flux_gev": 3100000.0,
                        "causal_drift_femtosec": 0.005,
                        "status": "SECURE_NOMINAL",
                    },
                    {
                        "array_id": "TCP-ORI-03",
                        "array_name": "Local Bubble Chrono-Stabilizer",
                        "sector": "Orion Spur Sector 7",
                        "sterile_neutrino_flux_gev": 2800000.0,
                        "causal_drift_femtosec": 0.001,
                        "status": "SECURE_NOMINAL",
                    },
                    {
                        "array_id": "TCP-PER-04",
                        "array_name": "Perseus Outer Causal Bastion",
                        "sector": "Perseus Sector 12",
                        "sterile_neutrino_flux_gev": 2400000.0,
                        "causal_drift_femtosec": 0.008,
                        "status": "SECURE_NOMINAL",
                    },
                ],
                "mitigation_events": [],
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

    def get_perimeter_posture(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "perimeter_id": data.get("perimeter_id", "TCP-MILKYWAY-CORE-SEC"),
            "causal_consistency_index_pct": data.get("causal_consistency_index_pct", 99.9998),
            "superluminal_detection_latency_ps": data.get("superluminal_detection_latency_ps", 0.014),
            "active_detector_arrays": len(data.get("detector_arrays", [])),
            "monitored_ctc_hotspots": data.get("monitored_ctc_hotspots", 12),
            "chronoclasm_dampening_readiness_pct": data.get("chronoclasm_dampening_readiness_pct", 99.96),
            "last_incident_timestamp": data.get("last_incident_timestamp"),
        }

    def get_detector_arrays(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("detector_arrays", [])

    def suppress_causal_anomaly(
        self, array_id: str, anomaly_type: str, dampening_energy_terajoules: float
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        arrays = data.get("detector_arrays", [])
        target_array = next((a for a in arrays if a["array_id"] == array_id), None)

        if not target_array:
            raise ValueError(f"Detector array {array_id} not found in Tachyonic Causal Perimeter registry.")

        if dampening_energy_terajoules <= 0:
            raise ValueError("Dampening energy must be greater than 0 terajoules.")

        # Stabilize drift
        target_array["causal_drift_femtosec"] = max(0.0001, round(target_array.get("causal_drift_femtosec", 0.005) * 0.5, 4))
        timestamp = datetime.now(timezone.utc).isoformat()
        data["last_incident_timestamp"] = timestamp

        event_id = f"MIT-CAUSAL-{len(data.get('mitigation_events', [])) + 101}"
        receipt = {
            "event_id": event_id,
            "array_id": array_id,
            "anomaly_type": anomaly_type,
            "dampening_energy_terajoules": float(dampening_energy_terajoules),
            "residual_drift_femtosec": target_array["causal_drift_femtosec"],
            "status": "SUPPRESSED_NEUTRALIZED",
            "timestamp": timestamp,
        }

        events = data.get("mitigation_events", [])
        events.append(receipt)
        data["mitigation_events"] = events[-50:]

        self._write_ledger(data)
        return receipt
