import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
LEDGER_PATH = os.path.join(ROOT_DIR, "artifacts", "infrastructure", "gravitational_wave_interferometer_ledger.json")

class GravitationalWaveInterferometerService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path
        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not os.path.exists(self.ledger_path):
            os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
            default_data = {
                "telemetry": {
                    "interferometer_id": "GWIS-LISA-DECIGO-DEEPSPACE-01",
                    "arm_length_km": 2500000.0,
                    "strain_sensitivity_h_per_sqrt_hz": 1.0e-21,
                    "carrier_wavelength_nm": 1064.0,
                    "heterodyne_frequency_mhz": 25.0,
                    "laser_phase_noise_rejection_db": -118.5,
                    "inter_satellite_optical_throughput_pbps": 1500.0,
                    "topological_optical_coherence_percent": 99.99997,
                    "status": "INTERFEROMETRIC_PHASE_LOCK_ACTIVE",
                    "active_constellation_arms": 4
                },
                "arms": [
                    {
                        "arm_id": "GWIS-ARM-LISA-ALPHA",
                        "constellation_pair": "SC1-SC2-HELIOCENTRIC",
                        "length_km": 2500000.0,
                        "laser_power_w": 2.0,
                        "carrier_phase_offset_rad": 0.00012,
                        "photodiode_shot_noise_relative": 0.00003,
                        "gravitational_sensor_status": "DRAG_FREE_TEST_MASS_FLOATING"
                    },
                    {
                        "arm_id": "GWIS-ARM-LISA-BETA",
                        "constellation_pair": "SC2-SC3-HELIOCENTRIC",
                        "length_km": 2500000.0,
                        "laser_power_w": 2.0,
                        "carrier_phase_offset_rad": 0.00015,
                        "photodiode_shot_noise_relative": 0.00004,
                        "gravitational_sensor_status": "DRAG_FREE_TEST_MASS_FLOATING"
                    },
                    {
                        "arm_id": "GWIS-ARM-DECIGO-PRECURSOR",
                        "constellation_pair": "SC3-SC1-HELIOCENTRIC",
                        "length_km": 1000.0,
                        "laser_power_w": 10.0,
                        "carrier_phase_offset_rad": 0.00008,
                        "photodiode_shot_noise_relative": 0.00002,
                        "gravitational_sensor_status": "FABRY_PEROT_RESONATOR_LOCKED"
                    },
                    {
                        "arm_id": "GWIS-ARM-TIANQIN-GEO",
                        "constellation_pair": "TQ1-TQ2-HIGH_EARTH_ORBIT",
                        "length_km": 170000.0,
                        "laser_power_w": 5.0,
                        "carrier_phase_offset_rad": 0.00010,
                        "photodiode_shot_noise_relative": 0.000025,
                        "gravitational_sensor_status": "INCLINED_CIRCULAR_SYNCHRONIZED"
                    }
                ],
                "history": []
            }
            with open(self.ledger_path, "w", encoding="utf-8") as f:
                json.dump(default_data, f, indent=2)

    def _read_ledger(self) -> Dict[str, Any]:
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_telemetry(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return data.get("telemetry", {})

    def get_arms(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("arms", [])

    def tune_phase(self, arm_id: str, phase_trim_rad: float = 0.00005) -> Dict[str, Any]:
        data = self._read_ledger()
        arms = data.get("arms", [])
        matched_arm = None
        for a in arms:
            if a["arm_id"] == arm_id:
                a["carrier_phase_offset_rad"] = round(max(0.00001, a["carrier_phase_offset_rad"] - phase_trim_rad), 6)
                a["photodiode_shot_noise_relative"] = round(max(0.000005, a["photodiode_shot_noise_relative"] * 0.95), 6)
                matched_arm = a
                break

        if not matched_arm:
            matched_arm = {
                "arm_id": arm_id,
                "constellation_pair": "HETERODYNE-DYNAMIC-NODE",
                "length_km": 2500000.0,
                "laser_power_w": 2.5,
                "carrier_phase_offset_rad": 0.00005,
                "photodiode_shot_noise_relative": 0.00001,
                "gravitational_sensor_status": "DYNAMIC_HETERODYNE_LOCKED"
            }
            arms.append(matched_arm)

        receipt = {
            "tuning_id": f"GWIS-TUNE-{uuid.uuid4().hex[:8].upper()}",
            "arm_id": arm_id,
            "carrier_phase_offset_rad": matched_arm["carrier_phase_offset_rad"],
            "phase_noise_rejection_db": -120.2,
            "optical_coherence_percent": 99.99998,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "status": "PHASE_LOCK_SYNCHRONIZED"
        }

        data.setdefault("history", []).append(receipt)
        self._write_ledger(data)
        return receipt

gravitational_wave_service = GravitationalWaveInterferometerService()
