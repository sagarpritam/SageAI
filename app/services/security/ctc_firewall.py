import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


class CTCFirewallService:
    def __init__(self, ledger_path: Optional[Path] = None):
        if ledger_path is None:
            self.ledger_path = (
                Path(__file__).resolve().parent.parent.parent.parent
                / "artifacts"
                / "security"
                / "ctc_firewall_ledger.json"
            )
        else:
            self.ledger_path = Path(ledger_path)

        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not self.ledger_path.exists():
            default_state = {
                "firewall_id": "CTC-FIREWALL-HAWKING-01",
                "chronology_protection_index_pct": 99.9999,
                "stress_energy_divergence_gev4": 8.45e32,
                "active_cauchy_horizons_monitored": 16,
                "sub_planckian_damping_arrays": 4,
                "causality_violation_quench_rate_pct": 99.995,
                "last_interception_timestamp": datetime.now(timezone.utc).isoformat(),
                "horizon_nodes": [
                    {
                        "horizon_id": "CTC-HORIZON-TIPLER",
                        "horizon_name": "Tipler Cylinder Relativistic Ergoregion",
                        "sector": "Sagittarius A* Orbital Domain",
                        "metric_strain_h": 1.2e-21,
                        "quantum_backreaction_gev": 4.5e28,
                        "status": "CHRONOLOGY_PROTECTION_ENFORCED",
                    },
                    {
                        "horizon_id": "CTC-HORIZON-KERR",
                        "horizon_name": "Kerr Ring Singularity Outer Boundary",
                        "sector": "Inner Ergosphere Core 0",
                        "metric_strain_h": 8.9e-22,
                        "quantum_backreaction_gev": 6.2e28,
                        "status": "CHRONOLOGY_PROTECTION_ENFORCED",
                    },
                    {
                        "horizon_id": "CTC-HORIZON-STRING",
                        "horizon_name": "Gott Relativistic Dual-String Intersection",
                        "sector": "Deep Halo Cosmic Filament",
                        "metric_strain_h": 1.5e-21,
                        "quantum_backreaction_gev": 3.8e28,
                        "status": "CHRONOLOGY_PROTECTION_ENFORCED",
                    },
                    {
                        "horizon_id": "CTC-HORIZON-WORMHOLE",
                        "horizon_name": "Cauchy Instability Gate Perimeter",
                        "sector": "Traversable Bridge Nexus Beta",
                        "metric_strain_h": 6.4e-22,
                        "quantum_backreaction_gev": 2.9e28,
                        "status": "CHRONOLOGY_PROTECTION_ENFORCED",
                    },
                ],
                "interception_events": [],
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

    def get_firewall_posture(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "firewall_id": data.get("firewall_id", "CTC-FIREWALL-HAWKING-01"),
            "chronology_protection_index_pct": data.get("chronology_protection_index_pct", 99.9999),
            "stress_energy_divergence_gev4": data.get("stress_energy_divergence_gev4", 8.45e32),
            "active_cauchy_horizons_monitored": data.get("active_cauchy_horizons_monitored", 16),
            "sub_planckian_damping_arrays": len(data.get("horizon_nodes", [])),
            "causality_violation_quench_rate_pct": data.get("causality_violation_quench_rate_pct", 99.995),
            "last_interception_timestamp": data.get("last_interception_timestamp"),
        }

    def get_horizon_nodes(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("horizon_nodes", [])

    def collapse_cauchy_instability(
        self, horizon_id: str, violation_vector: str, backreaction_joules: float
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        nodes = data.get("horizon_nodes", [])
        target_node = next((n for n in nodes if n["horizon_id"] == horizon_id), None)

        if not target_node:
            raise ValueError(f"Cauchy horizon {horizon_id} not found in CTC Firewall registry.")

        if backreaction_joules <= 0:
            raise ValueError("Backreaction energy must be greater than 0 Joules.")

        target_node["metric_strain_h"] = max(1e-23, round(target_node.get("metric_strain_h", 1e-21) * 0.5, 23))
        timestamp = datetime.now(timezone.utc).isoformat()
        data["last_interception_timestamp"] = timestamp

        event_id = f"CTC-INT-{len(data.get('interception_events', [])) + 501}"
        receipt = {
            "event_id": event_id,
            "horizon_id": horizon_id,
            "violation_vector": violation_vector,
            "backreaction_joules": float(backreaction_joules),
            "instability_damping_pct": 99.999,
            "status": "CAUCHY_HORIZON_COLLAPSED_SECURE",
            "timestamp": timestamp,
        }

        events = data.get("interception_events", [])
        events.append(receipt)
        data["interception_events"] = events[-50:]

        self._write_ledger(data)
        return receipt
