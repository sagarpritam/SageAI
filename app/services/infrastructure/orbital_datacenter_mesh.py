import json
import os
from datetime import datetime, timezone
from typing import Dict, Any, List

class OrbitalDatacenterMeshService:
    def __init__(self, ledger_path: str = None):
        if ledger_path is None:
            # 4 levels up: app/services/infrastructure/service.py -> app/services/infrastructure -> app/services -> app -> root
            root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
            self.ledger_path = os.path.join(root_dir, "artifacts", "infrastructure", "orbital_datacenter_ledger.json")
        else:
            self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Orbital Datacenter ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_mesh_telemetry(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "constellation_id": ledger.get("constellation_id", "orbital-dc-sspo-constellation-01"),
            "status": ledger.get("status", "ORBITAL_STATION_NOMINAL"),
            "orbit_type": ledger.get("orbit_type", "Sun-Synchronous Polar Orbit (SSPO, 550 km)"),
            "inclination_deg": ledger.get("inclination_deg", 97.4),
            "total_satellite_nodes": ledger.get("total_satellite_nodes", 16),
            "orbital_compute_capacity_pflops": ledger.get("orbital_compute_capacity_pflops", 128.0),
            "solar_power_efficiency_pct": ledger.get("solar_power_efficiency_pct", 100.0),
            "cooling_sink": ledger.get("cooling_sink", "Deep Space Radiative Thermal Panels (-270°C)"),
            "optical_isl_latency_ms": ledger.get("optical_isl_latency_ms", 2.4),
            "carbon_footprint_g_co2_per_kwh": ledger.get("carbon_footprint_g_co2_per_kwh", 0.0),
            "debris_avoidance_status": ledger.get("debris_avoidance_status", "CLEAR_CONJUNCTION_RISK_ZERO")
        }

    def get_nodes(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("nodes", [])

    def dispatch_inference_job(self, node_id: str = "sat-compute-sspo-01", workload: str = "Real-Time Hyperspectral Earth Observation Inference") -> Dict[str, Any]:
        ledger = self._read_ledger()
        nodes = ledger.get("nodes", [])
        
        target_node = next((n for n in nodes if n.get("node_id") == node_id), None)
        if not target_node:
            target_node = nodes[0] if nodes else {"node_id": node_id, "name": "Orbital Node"}

        now_str = datetime.now(timezone.utc).isoformat()
        job_id = f"ORB-DISPATCH-{int(datetime.now(timezone.utc).timestamp())}"
        
        target_node["status"] = "NOMINAL_COMPUTE_ACTIVE"
        target_node["last_telemetry"] = now_str

        job_entry = {
            "job_id": job_id,
            "timestamp": now_str,
            "target_node": target_node.get("node_id"),
            "workload": workload,
            "tokens_processed": 1450000,
            "latency_downlink_ms": 14.2,
            "status": "COMPLETED_IN_ORBIT"
        }

        if "job_dispatches" not in ledger:
            ledger["job_dispatches"] = []
        ledger["job_dispatches"].insert(0, job_entry)
        ledger["job_dispatches"] = ledger["job_dispatches"][:20]

        self._write_ledger(ledger)

        return {
            "success": True,
            "job_id": job_id,
            "target_node": target_node.get("node_id"),
            "workload": workload,
            "tokens_processed": 1450000,
            "latency_downlink_ms": 14.2,
            "timestamp": now_str,
            "status": "ORBITAL_INFERENCE_JOB_COMPLETED"
        }

orbital_datacenter_mesh = OrbitalDatacenterMeshService()
