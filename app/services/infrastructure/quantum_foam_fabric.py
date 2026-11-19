import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


class QuantumFoamFabricService:
    def __init__(self, ledger_path: Optional[Path] = None):
        if ledger_path is None:
            self.ledger_path = (
                Path(__file__).resolve().parent.parent.parent.parent
                / "artifacts"
                / "infrastructure"
                / "quantum_foam_fabric_ledger.json"
            )
        else:
            self.ledger_path = Path(ledger_path)

        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not self.ledger_path.exists():
            default_state = {
                "fabric_id": "QFWF-WHEELER-PLNK-01",
                "planck_length_meters": 1.616255e-35,
                "quantum_foam_density_g_cm3": 1.0e94,
                "foam_topological_genus_rate_hz": 4.85e43,
                "entanglement_bandwidth_qbits_sec": 1.25e45,
                "throat_diameter_planck_units": 1.42,
                "active_micro_wormhole_nodes": 4,
                "last_coherence_sync": datetime.now(timezone.utc).isoformat(),
                "wormhole_nodes": [
                    {
                        "node_id": "QFWF-NODE-ALPHA",
                        "node_name": "Wheeler Planck Fluctuation Gate Alpha",
                        "topological_genus": 840,
                        "throat_stability_pct": 99.998,
                        "flux_throughput_yotta_qbits": 580.0,
                        "status": "FOAM_TOPOLOGY_COHERENT",
                    },
                    {
                        "node_id": "QFWF-NODE-BETA",
                        "node_name": "Spacetime Foam Lattice Resonator Beta",
                        "topological_genus": 790,
                        "throat_stability_pct": 99.995,
                        "flux_throughput_yotta_qbits": 490.0,
                        "status": "FOAM_TOPOLOGY_COHERENT",
                    },
                    {
                        "node_id": "QFWF-NODE-GAMMA",
                        "node_name": "Sub-Planckian Entanglement Bridge Gamma",
                        "topological_genus": 920,
                        "throat_stability_pct": 99.999,
                        "flux_throughput_yotta_qbits": 620.0,
                        "status": "FOAM_TOPOLOGY_COHERENT",
                    },
                    {
                        "node_id": "QFWF-NODE-DELTA",
                        "node_name": "Micro-Cauchy Throat Anchor Delta",
                        "topological_genus": 710,
                        "throat_stability_pct": 99.992,
                        "flux_throughput_yotta_qbits": 430.0,
                        "status": "CALIBRATION_SYNCHRONIZED",
                    },
                ],
                "stabilization_events": [],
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
            "fabric_id": data.get("fabric_id", "QFWF-WHEELER-PLNK-01"),
            "planck_length_meters": data.get("planck_length_meters", 1.616255e-35),
            "quantum_foam_density_g_cm3": data.get("quantum_foam_density_g_cm3", 1.0e94),
            "foam_topological_genus_rate_hz": data.get("foam_topological_genus_rate_hz", 4.85e43),
            "entanglement_bandwidth_qbits_sec": data.get("entanglement_bandwidth_qbits_sec", 1.25e45),
            "throat_diameter_planck_units": data.get("throat_diameter_planck_units", 1.42),
            "active_micro_wormhole_nodes": data.get("active_micro_wormhole_nodes", len(data.get("wormhole_nodes", []))),
            "last_coherence_sync": data.get("last_coherence_sync", datetime.now(timezone.utc).isoformat()),
        }

    def list_nodes(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("wormhole_nodes", [])

    def stabilize_throat(
        self,
        node_id: str,
        target_flux_yotta_qbits: float = 600.0,
        flux_stabilization_planck: float = 1.38,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        nodes = data.get("wormhole_nodes", [])

        node_match = None
        for n in nodes:
            if n["node_id"] == node_id:
                node_match = n
                break

        if not node_match:
            node_match = {
                "node_id": node_id,
                "node_name": f"Dynamic Foam Resonator {node_id}",
                "topological_genus": 800,
                "throat_stability_pct": 99.994,
                "flux_throughput_yotta_qbits": target_flux_yotta_qbits,
                "status": "FOAM_TOPOLOGY_COHERENT",
            }
            nodes.append(node_match)

        node_match["flux_throughput_yotta_qbits"] = round(target_flux_yotta_qbits, 2)
        node_match["status"] = "FOAM_TOPOLOGY_COHERENT"

        event = {
            "event_id": f"QFWF-EVT-{len(data.get('stabilization_events', [])) + 1:04d}",
            "node_id": node_id,
            "target_flux_yotta_qbits": target_flux_yotta_qbits,
            "flux_stabilization_planck": flux_stabilization_planck,
            "throat_stability_pct": 99.999,
            "status": "THROAT_TOPOLOGICALLY_STABILIZED",
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }

        data.setdefault("stabilization_events", []).append(event)
        data["last_coherence_sync"] = datetime.now(timezone.utc).isoformat()
        self._write_ledger(data)
        return event
