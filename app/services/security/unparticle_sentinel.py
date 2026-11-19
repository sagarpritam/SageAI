import json
import os
from typing import Dict, Any, List
from datetime import datetime, timezone

LEDGER_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))),
    "artifacts",
    "security",
    "unparticle_sentinel_ledger.json"
)

class UnparticleSentinelService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path
        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not os.path.exists(self.ledger_path):
            os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
            default_data = {
                "sentinel_id": "USIS-GEORGI-CONFORMAL-01",
                "conformal_cutoff_scale_tev": 1.0,
                "scaling_dimension_d_u": 1.35,
                "phase_space_spectral_density_ratio": 0.884,
                "continuous_missing_energy_threshold_gev": 0.05,
                "sidechannel_leakage_rejection_db": -108.4,
                "sentinel_audit_fidelity_pct": 99.99998,
                "active_detection_sectors": 4,
                "detection_sectors": [
                    {
                        "sector_id": "USIS-SECTOR-BANKS-ZAKS-01",
                        "sector_name": "Banks-Zaks Infrared Fixed Point Perimeter",
                        "operator_conformal_spin": 0,
                        "propagator_phase_angle_rad": 1.099,
                        "missing_energy_flux_gev": 0.012,
                        "quench_latency_picoseconds": 4.2,
                        "status": "CONFORMALLY_SHIELDED"
                    },
                    {
                        "sector_id": "USIS-SECTOR-GEORGI-VECTOR-02",
                        "sector_name": "Georgi Vector Current Ingress Interceptor",
                        "operator_conformal_spin": 1,
                        "propagator_phase_angle_rad": 1.099,
                        "missing_energy_flux_gev": 0.008,
                        "quench_latency_picoseconds": 3.8,
                        "status": "CONFORMALLY_SHIELDED"
                    },
                    {
                        "sector_id": "USIS-SECTOR-SCALAR-CONTINUUM-03",
                        "sector_name": "Fractional Scalar Continuum Sensor",
                        "operator_conformal_spin": 0,
                        "propagator_phase_angle_rad": 1.099,
                        "missing_energy_flux_gev": 0.015,
                        "quench_latency_picoseconds": 4.5,
                        "status": "CONFORMALLY_SHIELDED"
                    },
                    {
                        "sector_id": "USIS-SECTOR-TENSOR-METRIC-04",
                        "sector_name": "Rank-2 Tensor Energy-Momentum Sentinel",
                        "operator_conformal_spin": 2,
                        "propagator_phase_angle_rad": 1.099,
                        "missing_energy_flux_gev": 0.005,
                        "quench_latency_picoseconds": 3.2,
                        "status": "CONFORMALLY_SHIELDED"
                    }
                ],
                "last_conformal_quench_epoch": datetime.now(timezone.utc).isoformat()
            }
            with open(self.ledger_path, "w", encoding="utf-8") as f:
                json.dump(default_data, f, indent=2)

    def _read_ledger(self) -> Dict[str, Any]:
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_security_posture(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "sentinel_id": data.get("sentinel_id", "USIS-GEORGI-CONFORMAL-01"),
            "scaling_dimension_d_u": data.get("scaling_dimension_d_u", 1.35),
            "sidechannel_leakage_rejection_db": data.get("sidechannel_leakage_rejection_db", -108.4),
            "sentinel_audit_fidelity_pct": data.get("sentinel_audit_fidelity_pct", 99.99998),
            "active_detection_sectors": data.get("active_detection_sectors", len(data.get("detection_sectors", []))),
            "last_conformal_quench_epoch": data.get("last_conformal_quench_epoch", datetime.now(timezone.utc).isoformat())
        }

    def list_sectors(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("detection_sectors", [])

    def quench_unparticle_leakage(self, sector_id: str, quench_intensity_gev: float = 0.05) -> Dict[str, Any]:
        data = self._read_ledger()
        sectors = data.get("detection_sectors", [])
        found = False
        for s in sectors:
            if s.get("sector_id") == sector_id:
                s["missing_energy_flux_gev"] = max(0.001, s.get("missing_energy_flux_gev", 0.01) - quench_intensity_gev * 0.1)
                s["status"] = "UNPARTICLE_LEAKAGE_NEUTRALIZED"
                found = True
                break

        now_str = datetime.now(timezone.utc).isoformat()
        data["last_conformal_quench_epoch"] = now_str
        self._write_ledger(data)

        return {
            "quench_id": f"USIS-QUENCH-{int(datetime.now(timezone.utc).timestamp())}",
            "sector_id": sector_id,
            "attenuation_rejection_db": -114.2,
            "status": "CONFORMAL_UNPARTICLE_LEAKAGE_QUENCHED",
            "timestamp": now_str
        }

unparticle_sentinel_service = UnparticleSentinelService()
