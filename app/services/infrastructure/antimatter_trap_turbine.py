import json
import os
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

LEDGER_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "..",
    "..",
    "artifacts",
    "infrastructure",
    "antimatter_trap_ledger.json",
)


class AntimatterTrapTurbineService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = os.path.abspath(ledger_path)

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Antimatter trap ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_telemetry(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "facility_id": ledger.get("facility_id", "penning-antimatter-microfusion-01"),
            "status": ledger.get("status", "CRYOGENIC_PENNING_TRAP_CONFINEMENT_NOMINAL"),
            "positron_storage_capacity": ledger.get("positron_storage_capacity", 1200000000000.0),
            "current_positron_count": ledger.get("current_positron_count", 840000000000.0),
            "trap_magnetic_field_tesla": ledger.get("trap_magnetic_field_tesla", 9.5),
            "containment_vacuum_torr": ledger.get("containment_vacuum_torr", 1.4e-14),
            "storage_half_life_days": ledger.get("storage_half_life_days", 420.0),
            "microfusion_peak_power_gw": ledger.get("microfusion_peak_power_gw", 2.45),
            "pulse_frequency_hz": ledger.get("pulse_frequency_hz", 120.0),
            "net_power_efficiency_pct": ledger.get("net_power_efficiency_pct", 96.8),
            "cooling_temperature_kelvin": ledger.get("cooling_temperature_kelvin", 0.015),
            "last_microfusion_pulse_timestamp": ledger.get("last_microfusion_pulse_timestamp"),
        }

    def list_traps(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("traps", [])

    def pulse_turbine(
        self, trap_id: str, positron_annihilation_count: float = 1500000000.0
    ) -> Dict[str, Any]:
        ledger = self._read_ledger()
        traps = ledger.get("traps", [])
        matched = next((t for t in traps if t["trap_id"] == trap_id), None)
        if not matched:
            target_name = f"Penning Trap {trap_id}"
        else:
            target_name = matched.get("name", trap_id)
            if matched.get("positron_inventory", 0) > positron_annihilation_count:
                matched["positron_inventory"] -= positron_annihilation_count

        receipt_id = f"ANTIMATTER-PULSE-{uuid.uuid4().hex[:6].upper()}"
        now_iso = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": receipt_id,
            "trap_id": trap_id,
            "trap_name": target_name,
            "positrons_annihilated": positron_annihilation_count,
            "microfusion_energy_joules": 8.5e8,
            "peak_power_gw": 2.45,
            "timestamp": now_iso,
            "status": "MICROFUSION_TURBINE_PEAK_SHAVED",
        }

        if "pulse_events" not in ledger:
            ledger["pulse_events"] = []
        ledger["pulse_events"].append(event)
        ledger["last_microfusion_pulse_timestamp"] = now_iso
        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "trap_id": trap_id,
            "trap_name": target_name,
            "positrons_annihilated": positron_annihilation_count,
            "peak_power_gw": 2.45,
            "timestamp": now_iso,
            "status": "MICROFUSION_TURBINE_PEAK_SHAVED",
        }
