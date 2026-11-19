import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


class VacuumDecaySentinelService:
    def __init__(self, ledger_path: Optional[Path] = None):
        if ledger_path is None:
            self.ledger_path = (
                Path(__file__).resolve().parent.parent.parent.parent
                / "artifacts"
                / "security"
                / "vacuum_decay_sentinel_ledger.json"
            )
        else:
            self.ledger_path = Path(ledger_path)

        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not self.ledger_path.exists():
            default_state = {
                "sentinel_id": "SENTINEL-VACUUM-DECAY-01",
                "metastability_confidence_pct": 99.9999,
                "higgs_quartic_coupling_lambda": 0.126,
                "sub_planckian_barrier_gev": 1.2e18,
                "active_bubble_detectors": 4,
                "nucleation_probability_per_hubble_volume": 1.4e-280,
                "last_scan_timestamp": datetime.now(timezone.utc).isoformat(),
                "bubble_detectors": [
                    {
                        "detector_id": "VDS-CORE-01",
                        "detector_name": "Planck-Scale Instanton Probe Alpha",
                        "sector": "Galactic Core Vacuum Domain",
                        "higgs_potential_delta_gev": 0.0001,
                        "bubble_radius_attometer": 0.002,
                        "status": "VACUUM_METASTABLE_SECURE",
                    },
                    {
                        "detector_id": "VDS-ORION-02",
                        "detector_name": "Orion Cloud Higgs Field Sentry",
                        "sector": "Orion Molecular Arm Sector",
                        "higgs_potential_delta_gev": 0.0002,
                        "bubble_radius_attometer": 0.001,
                        "status": "VACUUM_METASTABLE_SECURE",
                    },
                    {
                        "detector_id": "VDS-PERSEUS-03",
                        "detector_name": "Perseus False Vacuum Horizon Guard",
                        "sector": "Perseus Sector 8",
                        "higgs_potential_delta_gev": 0.0004,
                        "bubble_radius_attometer": 0.003,
                        "status": "VACUUM_METASTABLE_SECURE",
                    },
                    {
                        "detector_id": "VDS-VOID-04",
                        "detector_name": "Boötes Supervoid Deep Interferometer",
                        "sector": "Cosmic Void Sector Omega",
                        "higgs_potential_delta_gev": 0.0001,
                        "bubble_radius_attometer": 0.001,
                        "status": "VACUUM_METASTABLE_SECURE",
                    },
                ],
                "containment_events": [],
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

    def get_sentinel_posture(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "sentinel_id": data.get("sentinel_id", "SENTINEL-VACUUM-DECAY-01"),
            "metastability_confidence_pct": data.get("metastability_confidence_pct", 99.9999),
            "higgs_quartic_coupling_lambda": data.get("higgs_quartic_coupling_lambda", 0.126),
            "sub_planckian_barrier_gev": data.get("sub_planckian_barrier_gev", 1.2e18),
            "active_bubble_detectors": len(data.get("bubble_detectors", [])),
            "nucleation_probability_per_hubble_volume": data.get("nucleation_probability_per_hubble_volume", 1.4e-280),
            "last_scan_timestamp": data.get("last_scan_timestamp"),
        }

    def get_bubble_detectors(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("bubble_detectors", [])

    def quench_bubble_nucleation(
        self, detector_id: str, quench_field_intensity_gev: float
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        detectors = data.get("bubble_detectors", [])
        target_det = next((d for d in detectors if d["detector_id"] == detector_id), None)

        if not target_det:
            raise ValueError(f"Bubble detector {detector_id} not found in Vacuum Decay Sentinel registry.")

        if quench_field_intensity_gev <= 0:
            raise ValueError("Quench field intensity must be greater than 0 GeV.")

        target_det["higgs_potential_delta_gev"] = max(0.00001, round(target_det.get("higgs_potential_delta_gev", 0.0002) * 0.4, 5))
        timestamp = datetime.now(timezone.utc).isoformat()
        data["last_scan_timestamp"] = timestamp

        containment_id = f"CNT-VAC-{len(data.get('containment_events', [])) + 401}"
        receipt = {
            "containment_id": containment_id,
            "detector_id": detector_id,
            "quench_field_intensity_gev": float(quench_field_intensity_gev),
            "residual_instanton_action": round(1800.0 + quench_field_intensity_gev * 0.01, 2),
            "status": "BUBBLE_NUCLEATION_QUENCHED",
            "timestamp": timestamp,
        }

        events = data.get("containment_events", [])
        events.append(receipt)
        data["containment_events"] = events[-50:]

        self._write_ledger(data)
        return receipt
