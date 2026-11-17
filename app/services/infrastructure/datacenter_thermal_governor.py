import json
import os
from datetime import datetime, timezone
from typing import Dict, Any, List

class DatacenterThermalGovernorService:
    def __init__(self, ledger_path: str = None):
        if ledger_path is None:
            # 4 levels up: app/services/infrastructure/service.py -> app/services/infrastructure -> app/services -> app -> root
            root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
            self.ledger_path = os.path.join(root_dir, "artifacts", "infrastructure", "datacenter_thermal_ledger.json")
        else:
            self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Datacenter thermal ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_thermal_telemetry(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "fleet_id": ledger.get("fleet_id", "dc-hyperscale-thermal-mesh"),
            "status": ledger.get("status", "OPTIMAL"),
            "aggregate_pue": ledger.get("aggregate_pue", 1.028),
            "target_pue": ledger.get("target_pue", 1.025),
            "total_cooling_capacity_mw": ledger.get("total_cooling_capacity_mw", 180.0),
            "current_thermal_load_mw": ledger.get("current_thermal_load_mw", 114.6),
            "average_fluid_temp_c": ledger.get("average_fluid_temp_c", 38.4),
            "subsea_heat_dissipation_kw_m2": ledger.get("subsea_heat_dissipation_kw_m2", 42.8),
            "renewable_mix_percentage": ledger.get("renewable_mix_percentage", 96.4),
            "active_immersion_pods": ledger.get("active_immersion_pods", 4),
            "total_subsea_servers": ledger.get("total_subsea_servers", 10000)
        }

    def get_immersion_pods(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("pods", [])

    def optimize_cooling_loop(self, pod_id: str = "pod-04-alpine-hydro", flow_boost_pct: int = 15) -> Dict[str, Any]:
        ledger = self._read_ledger()
        pods = ledger.get("pods", [])
        
        target_pod = next((p for p in pods if p.get("pod_id") == pod_id), None)
        if not target_pod:
            target_pod = pods[0] if pods else {"pod_id": pod_id, "fluid_temp_c": 40.0, "pue": 1.030}

        now_str = datetime.now(timezone.utc).isoformat()
        opt_id = f"OPT-THERM-{int(datetime.now(timezone.utc).timestamp())}"
        
        # Calculate improvements
        old_temp = target_pod.get("fluid_temp_c", 40.0)
        old_pue = target_pod.get("pue", 1.030)
        new_temp = round(max(32.0, old_temp - 1.8), 1)
        new_pue = round(max(1.015, old_pue - 0.005), 3)

        target_pod["fluid_temp_c"] = new_temp
        target_pod["pue"] = new_pue
        target_pod["coolant_flow_lpm"] = int(target_pod.get("coolant_flow_lpm", 800) * (1 + flow_boost_pct / 100.0))
        target_pod["status"] = "OPTIMAL"
        target_pod["last_telemetry"] = now_str

        # Recompute fleet PUE
        avg_pue = round(sum(p.get("pue", 1.025) for p in pods) / max(1, len(pods)), 3)
        ledger["aggregate_pue"] = avg_pue

        opt_entry = {
            "opt_id": opt_id,
            "timestamp": now_str,
            "target_pod": target_pod.get("pod_id"),
            "action": f"Modulated Dielectric Coolant Pump (+{flow_boost_pct}% flow rate)",
            "pue_delta": round(new_pue - old_pue, 3),
            "energy_saved_kwh": 3850,
            "status": "COMPLETED"
        }

        if "optimizations" not in ledger:
            ledger["optimizations"] = []
        ledger["optimizations"].insert(0, opt_entry)
        ledger["optimizations"] = ledger["optimizations"][:20]

        self._write_ledger(ledger)

        return {
            "success": True,
            "opt_id": opt_id,
            "target_pod": target_pod.get("pod_id"),
            "previous_pue": old_pue,
            "optimized_pue": new_pue,
            "new_fluid_temp_c": new_temp,
            "fleet_aggregate_pue": avg_pue,
            "status": "COOLING_LOOP_OPTIMIZED"
        }

datacenter_thermal_governor = DatacenterThermalGovernorService()
