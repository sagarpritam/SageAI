import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/security/antimatter_graser_ledger.json",
    )
)


class AntimatterGraserService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "defense_mesh_id": "graser-directed-energy-mesh-01",
                "status": "GAMMA_RAY_LASER_PERIMETER_ARMED",
                "lasing_medium": "Bose-Einstein Condensate Positronium Annihilation",
                "photon_energy_kev": 511.0,
                "pulse_peak_power_terawatts": 145.0,
                "effective_range_km": 12500.0,
                "active_graser_turrets": 12,
                "targeting_tracking_jitter_microrad": 0.08,
                "atmospheric_penetration_bloom_suppression_pct": 99.4,
                "last_intercept_test_timestamp": datetime.now(timezone.utc).isoformat(),
                "emitters": [],
                "pulse_events": [],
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
            "defense_mesh_id": data.get("defense_mesh_id", "graser-directed-energy-mesh-01"),
            "status": data.get("status", "GAMMA_RAY_LASER_PERIMETER_ARMED"),
            "lasing_medium": data.get("lasing_medium", "Bose-Einstein Condensate Positronium Annihilation"),
            "photon_energy_kev": data.get("photon_energy_kev", 511.0),
            "pulse_peak_power_terawatts": data.get("pulse_peak_power_terawatts", 145.0),
            "effective_range_km": data.get("effective_range_km", 12500.0),
            "active_graser_turrets": data.get("active_graser_turrets", 12),
            "targeting_tracking_jitter_microrad": data.get("targeting_tracking_jitter_microrad", 0.08),
            "atmospheric_penetration_bloom_suppression_pct": data.get("atmospheric_penetration_bloom_suppression_pct", 99.4),
            "last_intercept_test_timestamp": data.get("last_intercept_test_timestamp", datetime.now(timezone.utc).isoformat()),
            "emitters_count": len(data.get("emitters", [])),
            "recent_events": data.get("pulse_events", [])[-5:],
        }

    def list_emitters(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("emitters", [])

    def fire_pulse(
        self,
        emitter_id: str = "graser-emitter-maunakea-01",
        target_azimuth: float = 142.5,
        target_elevation: float = 68.2,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        emitters = data.get("emitters", [])
        target = next((e for e in emitters if e.get("emitter_id") == emitter_id), None)
        emitter_name = target.get("name", emitter_id) if target else emitter_id

        event_id = f"GRASER-PLS-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": event_id,
            "emitter_id": emitter_id,
            "emitter_name": emitter_name,
            "target_azimuth_deg": target_azimuth,
            "target_elevation_deg": target_elevation,
            "positrons_annihilated_picograms": 450.0,
            "coherent_511kev_megajoules": 780.0,
            "target_ablation_status": "HYPERSONIC_TARGET_VAPORIZED",
            "timestamp": timestamp,
            "status": "COHERENT_GRASER_PULSE_FIRED",
        }

        data.setdefault("pulse_events", []).append(event)
        data["last_intercept_test_timestamp"] = timestamp
        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "emitter_id": emitter_id,
            "emitter_name": emitter_name,
            "photon_energy_kev": 511.0,
            "coherent_511kev_megajoules": 780.0,
            "target_ablation_status": "HYPERSONIC_TARGET_VAPORIZED",
            "status": "COHERENT_GRASER_PULSE_FIRED",
            "timestamp": timestamp,
        }
