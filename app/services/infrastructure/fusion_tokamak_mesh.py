import json
import os
from datetime import datetime, timezone
from typing import Dict, Any, List

class FusionTokamakMeshService:
    def __init__(self, ledger_path: str = None):
        if ledger_path is None:
            root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
            self.ledger_path = os.path.join(root_dir, "artifacts", "infrastructure", "fusion_tokamak_ledger.json")
        else:
            self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Fusion Tokamak ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_reactor_telemetry(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "reactor_id": ledger.get("reactor_id", "fusion-tokamak-hypercore-01"),
            "status": ledger.get("status", "STEADY_STATE_BURNING_PLASMA_ACTIVE"),
            "plasma_core_temp_million_c": ledger.get("plasma_core_temp_million_c", 145.0),
            "confinement_time_tau_s": ledger.get("confinement_time_tau_s", 4.85),
            "magnetic_toroidal_field_tesla": ledger.get("magnetic_toroidal_field_tesla", 13.5),
            "fusion_gain_q_factor": ledger.get("fusion_gain_q_factor", 14.2),
            "total_thermal_generation_mw": ledger.get("total_thermal_generation_mw", 750.0),
            "net_electrical_output_mw": ledger.get("net_electrical_output_mw", 520.0),
            "active_datacenter_load_mw": ledger.get("active_datacenter_load_mw", 420.0),
            "cooling_water_loop": ledger.get("cooling_water_loop", "CLOSED_LOOP_TRITIUM_HEAT_EXCHANGER"),
            "power_usage_effectiveness_pue": ledger.get("power_usage_effectiveness_pue", 1.018),
            "last_modulation_timestamp": ledger.get("last_modulation_timestamp", datetime.now(timezone.utc).isoformat())
        }

    def get_reactors(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("reactors", [])

    def modulate_tokamak_plasma(self, reactor_id: str = "reactor-torus-alpha-01", throttle_pct: float = 100.0) -> Dict[str, Any]:
        ledger = self._read_ledger()
        reactors = ledger.get("reactors", [])
        
        target = next((r for r in reactors if r.get("reactor_id") == reactor_id), None)
        if not target:
            target = reactors[0] if reactors else {"reactor_id": reactor_id, "name": "Target Tokamak Torus", "net_output_mw": 130.0}

        now_str = datetime.now(timezone.utc).isoformat()
        receipt_id = f"FUS-MOD-{int(datetime.now(timezone.utc).timestamp())}"
        
        target["status"] = "BURNING_PLASMA_LOCKED"
        net_mw = round(130.0 * (throttle_pct / 100.0), 1)
        target["net_output_mw"] = net_mw

        record = {
            "receipt_id": receipt_id,
            "reactor_id": target.get("reactor_id"),
            "magnetic_field_tesla": target.get("toroidal_field_tesla", 13.5),
            "plasma_throttle_pct": throttle_pct,
            "net_output_mw": net_mw,
            "timestamp": now_str,
            "status": "TOROIDAL_PLASMA_MODULATION_APPLIED"
        }

        ledger["last_modulation_timestamp"] = now_str
        if "plasma_modulation_records" not in ledger:
            ledger["plasma_modulation_records"] = []
        ledger["plasma_modulation_records"].insert(0, record)
        ledger["plasma_modulation_records"] = ledger["plasma_modulation_records"][:20]

        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "reactor_id": target.get("reactor_id"),
            "plasma_throttle_pct": throttle_pct,
            "net_output_mw": net_mw,
            "timestamp": now_str,
            "status": "TOROIDAL_PLASMA_MODULATION_APPLIED"
        }

fusion_tokamak_mesh = FusionTokamakMeshService()
