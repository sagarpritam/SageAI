import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/infrastructure/subsea_co2_mineralization_ledger.json",
    )
)


class SubseaCo2MineralizationService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "system_id": "subsea-basalt-mineralization-loop-01",
                "status": "OFFSHORE_BASALT_MINERALIZATION_ACTIVE",
                "total_annual_capacity_mt": 50.0,
                "cumulative_mineralized_co2_mt": 12.4,
                "reaction_kinetics_dissolution_months": 2.0,
                "injection_pressure_bar": 280.0,
                "seismic_integrity_index": 0.9998,
                "active_offshore_wellheads": 16,
                "subterranean_basalt_formation_km2": 4500.0,
                "permanence_guarantee_years": 100000,
                "last_injection_pulse_timestamp": datetime.now(timezone.utc).isoformat(),
                "injection_wells": [],
                "injection_events": [],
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

    def get_telemetry(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "system_id": data.get("system_id", "subsea-basalt-mineralization-loop-01"),
            "status": data.get("status", "OFFSHORE_BASALT_MINERALIZATION_ACTIVE"),
            "total_annual_capacity_mt": data.get("total_annual_capacity_mt", 50.0),
            "cumulative_mineralized_co2_mt": data.get("cumulative_mineralized_co2_mt", 12.4),
            "reaction_kinetics_dissolution_months": data.get("reaction_kinetics_dissolution_months", 2.0),
            "injection_pressure_bar": data.get("injection_pressure_bar", 280.0),
            "seismic_integrity_index": data.get("seismic_integrity_index", 0.9998),
            "active_offshore_wellheads": data.get("active_offshore_wellheads", 16),
            "subterranean_basalt_formation_km2": data.get("subterranean_basalt_formation_km2", 4500.0),
            "permanence_guarantee_years": data.get("permanence_guarantee_years", 100000),
            "last_injection_pulse_timestamp": data.get(
                "last_injection_pulse_timestamp", datetime.now(timezone.utc).isoformat()
            ),
            "injection_wells_count": len(data.get("injection_wells", [])),
            "recent_events": data.get("injection_events", [])[-5:],
        }

    def list_injection_wells(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("injection_wells", [])

    def inject_co2(
        self, well_id: str = "wellhead-reykjanes-ridge-01", injected_tons: float = 5000.0
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        wells = data.get("injection_wells", [])
        target = next((w for w in wells if w.get("well_id") == well_id), None)
        well_name = target.get("name", well_id) if target else well_id

        event_id = f"CO2-INJ-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": event_id,
            "well_id": well_id,
            "well_name": well_name,
            "injected_co2_metric_tons": injected_tons,
            "mineralization_ratio_pct": 98.4,
            "timestamp": timestamp,
            "status": "BASALTIC_MINERALIZATION_SEALED",
        }

        if "injection_events" not in data:
            data["injection_events"] = []
        data["injection_events"].append(event)
        data["last_injection_pulse_timestamp"] = timestamp

        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "well_id": well_id,
            "well_name": well_name,
            "injected_co2_metric_tons": injected_tons,
            "mineralization_ratio_pct": 98.4,
            "status": "BASALTIC_MINERALIZATION_SEALED",
            "timestamp": timestamp,
        }
