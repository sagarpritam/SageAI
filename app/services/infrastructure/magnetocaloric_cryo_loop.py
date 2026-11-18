import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/infrastructure/magnetocaloric_cryo_ledger.json",
    )
)


class MagnetocaloricCryoService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "cryo_system_id": "magnetocaloric-subkelvin-refrigeration-01",
                "status": "CONTINUOUS_ADR_SUBKELVIN_LOCKED",
                "refrigeration_technology": "Multi-Stage Continuous Adiabatic Demagnetization (CADR)",
                "magnetic_refrigerant": "Gadolinium Gallium Garnet (GGG) & Dysprosium Gallium Garnet (DGG)",
                "base_temperature_millikelvin": 15.0,
                "cryogenic_cooling_power_microwatts": 120.0,
                "supported_exascale_qubits": 100000,
                "cryocooler_pue": 1.006,
                "active_adr_stages": 6,
                "last_demagnetization_cycle_timestamp": datetime.now(timezone.utc).isoformat(),
                "stages": [],
                "demag_events": [],
            }
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_telemetry(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "cryo_system_id": ledger.get("cryo_system_id", "magnetocaloric-subkelvin-refrigeration-01"),
            "status": ledger.get("status", "CONTINUOUS_ADR_SUBKELVIN_LOCKED"),
            "refrigeration_technology": ledger.get("refrigeration_technology", "Multi-Stage Continuous Adiabatic Demagnetization (CADR)"),
            "magnetic_refrigerant": ledger.get("magnetic_refrigerant", "Gadolinium Gallium Garnet (GGG) & Dysprosium Gallium Garnet (DGG)"),
            "base_temperature_millikelvin": ledger.get("base_temperature_millikelvin", 15.0),
            "cryogenic_cooling_power_microwatts": ledger.get("cryogenic_cooling_power_microwatts", 120.0),
            "supported_exascale_qubits": ledger.get("supported_exascale_qubits", 100000),
            "cryocooler_pue": ledger.get("cryocooler_pue", 1.006),
            "active_adr_stages": ledger.get("active_adr_stages", 6),
            "last_demagnetization_cycle_timestamp": ledger.get("last_demagnetization_cycle_timestamp"),
        }

    def list_stages(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("stages", [])

    def demagnetize_cycle(
        self, stage_id: str, field_ramp_t_per_s: float = 0.25
    ) -> Dict[str, Any]:
        ledger = self._read_ledger()
        stages = ledger.get("stages", [])
        matched = next((s for s in stages if s["stage_id"] == stage_id), None)
        if not matched:
            target_name = f"Stage {stage_id}"
        else:
            target_name = matched.get("name", stage_id)
            matched["status"] = "STAGE_COOLED"

        receipt_id = f"CADR-DEMAG-{uuid.uuid4().hex[:6].upper()}"
        now_iso = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": receipt_id,
            "stage_id": stage_id,
            "stage_name": target_name,
            "field_ramp_t_per_s": field_ramp_t_per_s,
            "base_temp_mk": 15.0,
            "timestamp": now_iso,
            "status": "CADR_ENTROPY_REDUCED",
        }

        if "demag_events" not in ledger:
            ledger["demag_events"] = []
        ledger["demag_events"].append(event)
        ledger["last_demagnetization_cycle_timestamp"] = now_iso
        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "stage_id": stage_id,
            "stage_name": target_name,
            "field_ramp_t_per_s": field_ramp_t_per_s,
            "base_temp_mk": 15.0,
            "timestamp": now_iso,
            "status": "CADR_ENTROPY_REDUCED",
        }
