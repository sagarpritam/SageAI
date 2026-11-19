import json
import os
from typing import Dict, Any, List
from datetime import datetime, timezone

LEDGER_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))),
    "artifacts",
    "infrastructure",
    "axion_string_backbone_ledger.json"
)

class AxionStringBackboneService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path
        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not os.path.exists(self.ledger_path):
            os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
            default_data = {
                "backbone_id": "ASNB-TOPOLOGICAL-STRING-01",
                "peccei_quinn_breaking_scale_gev": 1.0e12,
                "domain_wall_number_n_dw": 1,
                "axion_photon_coupling_g_a_gamma_gev": 1.2e-14,
                "topological_tension_gev2": 1.0e24,
                "network_throughput_petabits_per_sec": 1000.0,
                "topological_coherence_pct": 99.99996,
                "active_resonators": 4,
                "string_wall_resonators": [
                    {
                        "resonator_id": "ASNB-RES-KIBBLE-ALPHA",
                        "resonator_name": "Kibble Cosmic Loop Ingress Hub",
                        "string_curvature_radius_au": 142.5,
                        "domain_wall_surface_tension_mev3": 4.8e9,
                        "resonant_frequency_ghz": 240.5,
                        "channel_capacity_tbps": 250000.0,
                        "status": "TOPOLOGICAL_SUPERLUMINAL_LOCKED"
                    },
                    {
                        "resonator_id": "ASNB-RES-VILENKIN-BETA",
                        "resonator_name": "Vilenkin Cuspidal Emission Relay",
                        "string_curvature_radius_au": 98.2,
                        "domain_wall_surface_tension_mev3": 4.8e9,
                        "resonant_frequency_ghz": 310.2,
                        "channel_capacity_tbps": 250000.0,
                        "status": "TOPOLOGICAL_SUPERLUMINAL_LOCKED"
                    },
                    {
                        "resonator_id": "ASNB-RES-HIKOSAKA-GAMMA",
                        "resonator_name": "Hikosaka Inter-Cluster Bridging Node",
                        "string_curvature_radius_au": 320.0,
                        "domain_wall_surface_tension_mev3": 4.8e9,
                        "resonant_frequency_ghz": 185.0,
                        "channel_capacity_tbps": 250000.0,
                        "status": "TOPOLOGICAL_SUPERLUMINAL_LOCKED"
                    },
                    {
                        "resonator_id": "ASNB-RES-SIKIVIE-DELTA",
                        "resonator_name": "Sikivie Cavity Primakoff Core",
                        "string_curvature_radius_au": 54.0,
                        "domain_wall_surface_tension_mev3": 4.8e9,
                        "resonant_frequency_ghz": 450.0,
                        "channel_capacity_tbps": 250000.0,
                        "status": "TOPOLOGICAL_SUPERLUMINAL_LOCKED"
                    }
                ],
                "last_harmonic_resonance_epoch": datetime.now(timezone.utc).isoformat()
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
        return {
            "backbone_id": data.get("backbone_id", "ASNB-TOPOLOGICAL-STRING-01"),
            "domain_wall_number_n_dw": data.get("domain_wall_number_n_dw", 1),
            "topological_tension_gev2": data.get("topological_tension_gev2", 1.0e24),
            "network_throughput_petabits_per_sec": data.get("network_throughput_petabits_per_sec", 1000.0),
            "topological_coherence_pct": data.get("topological_coherence_pct", 99.99996),
            "active_resonators": data.get("active_resonators", len(data.get("string_wall_resonators", []))),
            "last_harmonic_resonance_epoch": data.get("last_harmonic_resonance_epoch", datetime.now(timezone.utc).isoformat())
        }

    def list_resonators(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("string_wall_resonators", [])

    def resonate_domain_wall(self, resonator_id: str, frequency_ghz: float = 260.0) -> Dict[str, Any]:
        data = self._read_ledger()
        resonators = data.get("string_wall_resonators", [])
        found = False
        for r in resonators:
            if r.get("resonator_id") == resonator_id:
                r["resonant_frequency_ghz"] = frequency_ghz
                r["status"] = "RESONANCE_HARMONIC_LOCKED"
                found = True
                break

        now_str = datetime.now(timezone.utc).isoformat()
        data["last_harmonic_resonance_epoch"] = now_str
        self._write_ledger(data)

        return {
            "resonance_id": f"ASNB-RES-{int(datetime.now(timezone.utc).timestamp())}",
            "resonator_id": resonator_id,
            "tuned_frequency_ghz": frequency_ghz,
            "q_factor_achieved": 2.85e8,
            "status": "AXION_DOMAIN_WALL_RESONANCE_OPTIMAL",
            "timestamp": now_str
        }

axion_string_backbone_service = AxionStringBackboneService()
