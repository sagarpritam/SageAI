import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/infrastructure/matrioshka_brain_ledger.json",
    )
)


class MatrioshkaBrainService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "brain_id": "matrioshka-brain-sol-01",
                "status": "NESTED_DYSON_COMPUTATION_ACTIVE",
                "architecture": "4-Tier Nested Thermodynamic Reversible Optical Quantum Computing Mesh",
                "total_computational_capacity_flops": 1.4e42,
                "optical_quantum_cores": 1048576,
                "landauer_energy_efficiency_pct": 99.94,
                "nested_thermodynamic_delta_kelvin": 270.0,
                "planetary_simulations_active": 64,
                "active_optical_interconnect_petabits": 8500.0,
                "last_computation_dispatch_timestamp": datetime.now(timezone.utc).isoformat(),
                "shells": [],
                "dispatch_events": [],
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
            "brain_id": data.get("brain_id", "matrioshka-brain-sol-01"),
            "status": data.get("status", "NESTED_DYSON_COMPUTATION_ACTIVE"),
            "architecture": data.get(
                "architecture",
                "4-Tier Nested Thermodynamic Reversible Optical Quantum Computing Mesh",
            ),
            "total_computational_capacity_flops": data.get("total_computational_capacity_flops", 1.4e42),
            "optical_quantum_cores": data.get("optical_quantum_cores", 1048576),
            "landauer_energy_efficiency_pct": data.get("landauer_energy_efficiency_pct", 99.94),
            "nested_thermodynamic_delta_kelvin": data.get("nested_thermodynamic_delta_kelvin", 270.0),
            "planetary_simulations_active": data.get("planetary_simulations_active", 64),
            "active_optical_interconnect_petabits": data.get("active_optical_interconnect_petabits", 8500.0),
            "last_computation_dispatch_timestamp": data.get(
                "last_computation_dispatch_timestamp",
                datetime.now(timezone.utc).isoformat(),
            ),
            "shells_count": len(data.get("shells", [])),
            "recent_dispatches": data.get("dispatch_events", [])[-5:],
        }

    def list_shells(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("shells", [])

    def dispatch_compute(
        self,
        shell_id: str = "shell-tier-1-inner",
        flops_allocated_yotta: float = 250.0,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        shells = data.get("shells", [])
        matched = next((s for s in shells if s.get("shell_id") == shell_id), None)
        shell_name = matched.get("name") if matched else "Shell Alpha (Inner High-Temp Radiator)"
        temp_k = matched.get("operating_temp_kelvin", 320.0) if matched else 320.0

        dispatch_id = f"matrioshka-disp-{uuid.uuid4().hex[:8]}"
        timestamp = datetime.now(timezone.utc).isoformat()

        receipt = {
            "dispatch_id": dispatch_id,
            "shell_id": shell_id,
            "shell_name": shell_name,
            "operating_temp_kelvin": float(temp_k),
            "flops_allocated_yotta": float(flops_allocated_yotta),
            "landauer_efficiency_pct": 99.94,
            "optical_qubits_engaged": 262144,
            "thermal_dissipation_megawatts": 42.8,
            "simulation_convergence_fidelity_pct": 99.9999,
            "timestamp": timestamp,
            "status": "MATRIOSHKA_COMPUTATION_DISPATCHED",
            "success": True,
        }

        data["last_computation_dispatch_timestamp"] = timestamp
        if "dispatch_events" not in data:
            data["dispatch_events"] = []
        data["dispatch_events"].append(receipt)
        self._write_ledger(data)
        return receipt
