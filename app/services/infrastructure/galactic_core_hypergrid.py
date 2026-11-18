import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


class GalacticCoreHypergridService:
    def __init__(self, ledger_path: Optional[Path] = None):
        if ledger_path is None:
            self.ledger_path = (
                Path(__file__).resolve().parent.parent.parent.parent
                / "artifacts"
                / "infrastructure"
                / "galactic_core_hypergrid_ledger.json"
            )
        else:
            self.ledger_path = Path(ledger_path)

        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not self.ledger_path.exists():
            default_state = {
                "grid_id": "GCH-SGR-A-01",
                "core_target": "Sagittarius A* Ergosphere",
                "penrose_extraction_efficiency_pct": 92.4,
                "spin_parameter_a": 0.94,
                "total_power_harvested_exawatts": 84500.0,
                "magnetic_reconnection_ring_stability_pct": 99.88,
                "active_subgrid_nodes": 4,
                "last_modulation_timestamp": datetime.now(timezone.utc).isoformat(),
                "subgrid_nodes": [
                    {
                        "node_id": "SGR-RING-01",
                        "node_name": "Inner Ergosphere Dynamo Alpha",
                        "distance_rs": 1.25,
                        "flux_exawatts": 26500.0,
                        "plasma_beta": 0.042,
                        "status": "HARVESTING_OPTIMAL",
                    },
                    {
                        "node_id": "SGR-RING-02",
                        "node_name": "Relativistic Jet Tap Beta",
                        "distance_rs": 2.10,
                        "flux_exawatts": 23000.0,
                        "plasma_beta": 0.051,
                        "status": "HARVESTING_OPTIMAL",
                    },
                    {
                        "node_id": "SGR-RELAY-03",
                        "node_name": "Orion Trunk Waveguide Concentrator",
                        "distance_rs": 15.0,
                        "flux_exawatts": 18500.0,
                        "plasma_beta": 0.019,
                        "status": "RELAY_SYNCHRONIZED",
                    },
                    {
                        "node_id": "SGR-RELAY-04",
                        "node_name": "Perseus Deep Conduit Node",
                        "distance_rs": 32.5,
                        "flux_exawatts": 16500.0,
                        "plasma_beta": 0.023,
                        "status": "RELAY_SYNCHRONIZED",
                    },
                ],
                "dispatch_history": [],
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

    def get_telemetry(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "grid_id": data.get("grid_id", "GCH-SGR-A-01"),
            "core_target": data.get("core_target", "Sagittarius A* Ergosphere"),
            "penrose_extraction_efficiency_pct": data.get("penrose_extraction_efficiency_pct", 92.4),
            "spin_parameter_a": data.get("spin_parameter_a", 0.94),
            "total_power_harvested_exawatts": data.get("total_power_harvested_exawatts", 84500.0),
            "magnetic_reconnection_ring_stability_pct": data.get("magnetic_reconnection_ring_stability_pct", 99.88),
            "active_subgrid_nodes": len(data.get("subgrid_nodes", [])),
            "last_modulation_timestamp": data.get("last_modulation_timestamp"),
        }

    def get_subgrid_nodes(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("subgrid_nodes", [])

    def modulate_power(self, node_id: str, target_arm: str, modulated_power_exawatts: float) -> Dict[str, Any]:
        data = self._read_ledger()
        nodes = data.get("subgrid_nodes", [])
        target_node = next((n for n in nodes if n["node_id"] == node_id), None)

        if not target_node:
            raise ValueError(f"Subgrid node {node_id} not found in Galactic Core HyperGrid registry.")

        if modulated_power_exawatts <= 0:
            raise ValueError("Modulated power must be greater than 0 exawatts.")

        target_node["flux_exawatts"] = round(target_node.get("flux_exawatts", 20000.0) + modulated_power_exawatts * 0.1, 2)
        total_power = round(data.get("total_power_harvested_exawatts", 84500.0) + modulated_power_exawatts * 0.1, 2)
        data["total_power_harvested_exawatts"] = total_power

        timestamp = datetime.now(timezone.utc).isoformat()
        data["last_modulation_timestamp"] = timestamp

        dispatch_id = f"DSP-SGR-{len(data.get('dispatch_history', [])) + 101}"
        receipt = {
            "dispatch_id": dispatch_id,
            "node_id": node_id,
            "target_arm": target_arm,
            "modulated_power_exawatts": float(modulated_power_exawatts),
            "penrose_efficiency_pct": data.get("penrose_extraction_efficiency_pct", 92.4),
            "status": "DISPATCHED_INTO_HYPERGRID",
            "timestamp": timestamp,
        }

        history = data.get("dispatch_history", [])
        history.append(receipt)
        data["dispatch_history"] = history[-50:]

        self._write_ledger(data)
        return receipt
