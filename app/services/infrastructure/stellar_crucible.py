import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


class StellarCrucibleService:
    def __init__(self, ledger_path: Optional[Path] = None):
        if ledger_path is None:
            self.ledger_path = (
                Path(__file__).resolve().parent.parent.parent.parent
                / "artifacts"
                / "infrastructure"
                / "stellar_crucible_ledger.json"
            )
        else:
            self.ledger_path = Path(ledger_path)

        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not self.ledger_path.exists():
            default_state = {
                "crucible_id": "CRUCIBLE-ORION-KL-01",
                "nebular_locus": "Orion Molecular Cloud 1 (OMC-1)",
                "accretion_rate_solar_masses_yr": 0.045,
                "core_confinement_field_tesla": 8450.0,
                "total_protostellar_cores_ignited": 16,
                "nucleosynthesis_efficiency_pct": 99.42,
                "active_magnetic_pinches": 4,
                "last_ignition_timestamp": datetime.now(timezone.utc).isoformat(),
                "protostellar_cores": [
                    {
                        "core_id": "CORE-OMC1-ALPHA",
                        "core_name": "Theta1 Orionis Progenitor Alpha",
                        "mass_solar_masses": 12.4,
                        "core_temp_mega_kelvin": 42.5,
                        "magnetic_pinch_tesla": 8500.0,
                        "status": "STELLAR_NUCLEOSYNTHESIS_ACTIVE",
                    },
                    {
                        "core_id": "CORE-OMC1-BETA",
                        "core_name": "Becklin-Neugebauer Accretion Node",
                        "mass_solar_masses": 8.7,
                        "core_temp_mega_kelvin": 36.2,
                        "magnetic_pinch_tesla": 8200.0,
                        "status": "STELLAR_NUCLEOSYNTHESIS_ACTIVE",
                    },
                    {
                        "core_id": "CORE-OMC1-GAMMA",
                        "core_name": "Kleinmann-Low Deep Protostar",
                        "mass_solar_masses": 15.1,
                        "core_temp_mega_kelvin": 48.0,
                        "magnetic_pinch_tesla": 8900.0,
                        "status": "STELLAR_NUCLEOSYNTHESIS_ACTIVE",
                    },
                    {
                        "core_id": "CORE-OMC1-DELTA",
                        "core_name": "Trapezium Outflow Feeder",
                        "mass_solar_masses": 6.2,
                        "core_temp_mega_kelvin": 28.5,
                        "magnetic_pinch_tesla": 7800.0,
                        "status": "ACCRETION_STABILIZED",
                    },
                ],
                "ignition_history": [],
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

    def get_crucible_telemetry(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "crucible_id": data.get("crucible_id", "CRUCIBLE-ORION-KL-01"),
            "nebular_locus": data.get("nebular_locus", "Orion Molecular Cloud 1 (OMC-1)"),
            "accretion_rate_solar_masses_yr": data.get("accretion_rate_solar_masses_yr", 0.045),
            "core_confinement_field_tesla": data.get("core_confinement_field_tesla", 8450.0),
            "total_protostellar_cores_ignited": data.get("total_protostellar_cores_ignited", 16),
            "nucleosynthesis_efficiency_pct": data.get("nucleosynthesis_efficiency_pct", 99.42),
            "active_magnetic_pinches": len(data.get("protostellar_cores", [])),
            "last_ignition_timestamp": data.get("last_ignition_timestamp"),
        }

    def get_protostellar_cores(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("protostellar_cores", [])

    def trigger_stellar_ignition(
        self, core_id: str, deuterium_feed_rate_kg_sec: float, confinement_field_tesla: float
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        cores = data.get("protostellar_cores", [])
        target_core = next((c for c in cores if c["core_id"] == core_id), None)

        if not target_core:
            raise ValueError(f"Protostellar core {core_id} not found in Stellar Crucible registry.")

        if deuterium_feed_rate_kg_sec <= 0:
            raise ValueError("Deuterium feed rate must be greater than 0 kg/sec.")

        target_core["core_temp_mega_kelvin"] = round(target_core.get("core_temp_mega_kelvin", 40.0) + 1.5, 2)
        target_core["magnetic_pinch_tesla"] = float(confinement_field_tesla)
        data["total_protostellar_cores_ignited"] = data.get("total_protostellar_cores_ignited", 16) + 1

        timestamp = datetime.now(timezone.utc).isoformat()
        data["last_ignition_timestamp"] = timestamp

        ignition_id = f"IGN-OMC1-{len(data.get('ignition_history', [])) + 701}"
        receipt = {
            "ignition_id": ignition_id,
            "core_id": core_id,
            "deuterium_feed_rate_kg_sec": float(deuterium_feed_rate_kg_sec),
            "confinement_field_tesla": float(confinement_field_tesla),
            "thermal_output_yottawatts": round(1.25 + deuterium_feed_rate_kg_sec * 0.002, 3),
            "status": "IGNITION_CONFIRMED",
            "timestamp": timestamp,
        }

        history = data.get("ignition_history", [])
        history.append(receipt)
        data["ignition_history"] = history[-50:]

        self._write_ledger(data)
        return receipt
