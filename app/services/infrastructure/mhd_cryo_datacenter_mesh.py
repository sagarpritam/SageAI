import json
import os
from datetime import datetime, timezone
from typing import Dict, Any, List

class MhdCryoDatacenterMeshService:
    def __init__(self, ledger_path: str = None):
        if ledger_path is None:
            root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
            self.ledger_path = os.path.join(root_dir, "artifacts", "infrastructure", "mhd_cryo_datacenter_ledger.json")
        else:
            self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"MHD Cryo Datacenter ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_reactor_telemetry(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "datacenter_id": ledger.get("datacenter_id", "mhd-subsea-cryo-cluster-01"),
            "status": ledger.get("status", "ABYSSAL_MHD_CRYO_EQUILIBRIUM"),
            "ocean_depth_m": ledger.get("ocean_depth_m", 3200.0),
            "ambient_seawater_temp_c": ledger.get("ambient_seawater_temp_c", 1.8),
            "cryo_coolant_temp_c": ledger.get("cryo_coolant_temp_c", -42.5),
            "mhd_pump_magnetic_field_tesla": ledger.get("mhd_pump_magnetic_field_tesla", 8.5),
            "seawater_volumetric_flow_m3_s": ledger.get("seawater_volumetric_flow_m3_s", 1450.0),
            "total_compute_capacity_mw": ledger.get("total_compute_capacity_mw", 180.0),
            "cooling_pue": ledger.get("cooling_pue", 1.012),
            "moving_mechanical_parts": ledger.get("moving_mechanical_parts", 0),
            "acoustic_stealth_db": ledger.get("acoustic_stealth_db", 14.2),
            "last_modulation_timestamp": ledger.get("last_modulation_timestamp", datetime.now(timezone.utc).isoformat())
        }

    def get_pods(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("pods", [])

    def modulate_mhd_pump(self, pod_id: str = "pod-mhd-abyssal-01", target_magnetic_field_tesla: float = 8.8) -> Dict[str, Any]:
        ledger = self._read_ledger()
        pods = ledger.get("pods", [])
        
        target = next((p for p in pods if p.get("pod_id") == pod_id), None)
        if not target:
            target = pods[0] if pods else {"pod_id": pod_id, "name": "Target Abyssal Pod", "flow_rate_m3_s": 380.0}

        now_str = datetime.now(timezone.utc).isoformat()
        receipt_id = f"MHD-PUMP-{int(datetime.now(timezone.utc).timestamp())}"
        
        target["status"] = "SUPERCONDUCTING_LOCKED"
        target["magnetic_field_t"] = target_magnetic_field_tesla
        target["flow_rate_m3_s"] = round(380.0 * (target_magnetic_field_tesla / 8.5), 1)

        record = {
            "receipt_id": receipt_id,
            "pod_id": target.get("pod_id"),
            "target_magnetic_field_tesla": target_magnetic_field_tesla,
            "seawater_volumetric_flow_m3_s": target["flow_rate_m3_s"],
            "coolant_delta_c": -0.6,
            "timestamp": now_str,
            "status": "MHD_CONVECTION_OPTIMIZED"
        }

        ledger["last_modulation_timestamp"] = now_str
        if "pump_modulation_records" not in ledger:
            ledger["pump_modulation_records"] = []
        ledger["pump_modulation_records"].insert(0, record)
        ledger["pump_modulation_records"] = ledger["pump_modulation_records"][:20]

        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "pod_id": target.get("pod_id"),
            "target_magnetic_field_tesla": target_magnetic_field_tesla,
            "seawater_volumetric_flow_m3_s": target["flow_rate_m3_s"],
            "timestamp": now_str,
            "status": "MHD_CONVECTION_OPTIMIZED"
        }

mhd_cryo_datacenter_mesh = MhdCryoDatacenterMeshService()
