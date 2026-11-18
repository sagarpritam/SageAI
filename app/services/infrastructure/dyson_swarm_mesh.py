import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/infrastructure/dyson_swarm_ledger.json",
    )
)


class DysonSwarmService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "swarm_id": "dyson-swarm-mesh-01",
                "status": "CIRCUMSOLAR_BEAMING_SYNCHRONIZED",
                "swarm_architecture": "Circumsolar Concentrated Photovoltaic Swarm & Phased Gyrotron Rectenna Mesh",
                "orbital_perihelion_au": 0.28,
                "total_harvested_power_petawatts": 120.0,
                "beamed_microwave_frequency_ghz": 140.0,
                "rectenna_conversion_efficiency_pct": 94.6,
                "active_collector_satellites": 1250000,
                "target_planetary_rectennas": 16,
                "orbital_pointing_accuracy_microrad": 0.015,
                "last_energy_beam_timestamp": datetime.now(timezone.utc).isoformat(),
                "collectors": [],
                "beaming_events": [],
            }
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_telemetry(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "swarm_id": data.get("swarm_id", "dyson-swarm-mesh-01"),
            "status": data.get("status", "CIRCUMSOLAR_BEAMING_SYNCHRONIZED"),
            "swarm_architecture": data.get(
                "swarm_architecture",
                "Circumsolar Concentrated Photovoltaic Swarm & Phased Gyrotron Rectenna Mesh",
            ),
            "orbital_perihelion_au": data.get("orbital_perihelion_au", 0.28),
            "total_harvested_power_petawatts": data.get(
                "total_harvested_power_petawatts", 120.0
            ),
            "beamed_microwave_frequency_ghz": data.get(
                "beamed_microwave_frequency_ghz", 140.0
            ),
            "rectenna_conversion_efficiency_pct": data.get(
                "rectenna_conversion_efficiency_pct", 94.6
            ),
            "active_collector_satellites": data.get(
                "active_collector_satellites", 1250000
            ),
            "target_planetary_rectennas": data.get(
                "target_planetary_rectennas", 16
            ),
            "orbital_pointing_accuracy_microrad": data.get(
                "orbital_pointing_accuracy_microrad", 0.015
            ),
            "last_energy_beam_timestamp": data.get(
                "last_energy_beam_timestamp",
                datetime.now(timezone.utc).isoformat(),
            ),
            "collectors_count": len(data.get("collectors", [])),
            "recent_beams": data.get("beaming_events", [])[-5:],
        }

    def list_collectors(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("collectors", [])

    def beam_energy(
        self,
        collector_id: str = "swarm-ring-inner-01",
        duration_seconds: float = 3600.0,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        collectors = data.get("collectors", [])
        matched = next(
            (c for c in collectors if c.get("collector_id") == collector_id),
            None,
        )
        collector_name = (
            matched.get("name") if matched else "Inner Mercury Perihelion Ring Alpha"
        )
        target_rectenna = (
            matched.get("rectenna_target")
            if matched
            else "Sahara Desert Planetary Rectenna"
        )
        power_output = matched.get("power_capacity_petawatts", 35.0) if matched else 35.0

        beam_id = f"beam-pulse-{uuid.uuid4().hex[:8]}"
        timestamp = datetime.now(timezone.utc).isoformat()
        energy_transferred = power_output * 1000.0 * (duration_seconds / 3600.0) * 12.0

        receipt = {
            "beam_id": beam_id,
            "collector_id": collector_id,
            "collector_name": collector_name,
            "target_rectenna": target_rectenna,
            "beam_duration_seconds": float(duration_seconds),
            "power_output_petawatts": power_output,
            "energy_transferred_terajoules": float(energy_transferred),
            "gyrotron_thermal_margin_pct": 89.2,
            "timestamp": timestamp,
            "status": "MICROWAVE_ENERGY_BEAMED",
            "success": True,
        }

        data["last_energy_beam_timestamp"] = timestamp
        if "beaming_events" not in data:
            data["beaming_events"] = []
        data["beaming_events"].append(receipt)
        self._write_ledger(data)
        return receipt
