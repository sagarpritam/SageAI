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
    "stellarator_hypergrid_ledger.json",
)


class StellaratorHypergridService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = os.path.abspath(ledger_path)

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Stellarator ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_telemetry(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "reactor_id": ledger.get("reactor_id", "stellarator-quasi-isodynamic-01"),
            "status": ledger.get("status", "DISRUPTION_FREE_STEADY_STATE_ACTIVE"),
            "magnetic_configuration": ledger.get("magnetic_configuration", "Quasi-Isodynamic 3D Modular Coil Field"),
            "steady_state_plasma_runtime_hours": ledger.get("steady_state_plasma_runtime_hours", 1440.0),
            "peak_magnetic_field_tesla": ledger.get("peak_magnetic_field_tesla", 16.2),
            "fuel_mixture": ledger.get("fuel_mixture", "Hydrogen / Boron-11 Aneutronic (p-11B)"),
            "tritium_blanket_required": ledger.get("tritium_blanket_required", False),
            "net_electrical_output_mw": ledger.get("net_electrical_output_mw", 680.0),
            "direct_mhd_tap_efficiency_pct": ledger.get("direct_mhd_tap_efficiency_pct", 72.4),
            "datacenter_pue": ledger.get("datacenter_pue", 1.012),
            "active_modular_coils": ledger.get("active_modular_coils", 50),
            "last_modulation_timestamp": ledger.get("last_modulation_timestamp"),
        }

    def list_coils(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("coils", [])

    def modulate_stellarator(
        self, coil_id: str, shear_correction_pct: float = 2.4
    ) -> Dict[str, Any]:
        ledger = self._read_ledger()
        coils = ledger.get("coils", [])
        matched = next((c for c in coils if c["coil_id"] == coil_id), None)
        if not matched:
            target_name = f"Coil {coil_id}"
        else:
            target_name = matched.get("name", coil_id)
            matched["status"] = "SUPERCONDUCTING_LOCKED"

        receipt_id = f"STEL-MOD-{uuid.uuid4().hex[:6].upper()}"
        now_iso = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": receipt_id,
            "coil_id": coil_id,
            "coil_name": target_name,
            "magnetic_shear_correction_pct": shear_correction_pct,
            "mhd_tap_output_mw": 680.0,
            "timestamp": now_iso,
            "status": "STELLARATOR_ISODYNAMIC_OPTIMIZED",
        }

        if "modulation_events" not in ledger:
            ledger["modulation_events"] = []
        ledger["modulation_events"].append(event)
        ledger["last_modulation_timestamp"] = now_iso
        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "coil_id": coil_id,
            "coil_name": target_name,
            "shear_correction_pct": shear_correction_pct,
            "output_mw": 680.0,
            "timestamp": now_iso,
            "status": "STELLARATOR_ISODYNAMIC_OPTIMIZED",
        }
