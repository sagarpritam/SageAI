import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


class VacuumBirefringenceCloakService:
    def __init__(self, ledger_path: Optional[Path] = None):
        if ledger_path is None:
            self.ledger_path = (
                Path(__file__).resolve().parent.parent.parent.parent
                / "artifacts"
                / "security"
                / "vacuum_birefringence_cloak_ledger.json"
            )
        else:
            self.ledger_path = Path(ledger_path)

        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not self.ledger_path.exists():
            default_state = {
                "cloak_id": "VBCL-HEISENBERG-EULER-01",
                "critical_schwinger_field_tesla": 4.41e9,
                "vacuum_birefringence_delta_n": 3.65e-10,
                "radar_cross_section_attenuation_db": -98.5,
                "gamma_absorption_polarization_pct": 99.9998,
                "active_cloak_nodes": 4,
                "last_polarization_cycle": datetime.now(timezone.utc).isoformat(),
                "cloak_nodes": [
                    {
                        "node_id": "VBCL-NODE-PRIME",
                        "node_name": "Galactic Command QED Birefringence Array",
                        "magnetic_field_tesla": 2.45e9,
                        "optical_depth_warping": 4.8e-8,
                        "attenuation_db": -104.2,
                        "status": "VACUUM_POLARIZATION_LOCKED",
                    },
                    {
                        "node_id": "VBCL-NODE-DEFENSE",
                        "node_name": "Perimeter Schwinger Polarizer Node",
                        "magnetic_field_tesla": 2.15e9,
                        "optical_depth_warping": 4.2e-8,
                        "attenuation_db": -99.5,
                        "status": "VACUUM_POLARIZATION_LOCKED",
                    },
                    {
                        "node_id": "VBCL-NODE-NEXUS",
                        "node_name": "Tachyonic Refractive Warp Emitter",
                        "magnetic_field_tesla": 1.95e9,
                        "optical_depth_warping": 3.8e-8,
                        "attenuation_db": -96.8,
                        "status": "VACUUM_POLARIZATION_LOCKED",
                    },
                    {
                        "node_id": "VBCL-NODE-HORIZON",
                        "node_name": "Event Horizon Shadow Mask Sentry",
                        "magnetic_field_tesla": 1.65e9,
                        "optical_depth_warping": 3.1e-8,
                        "attenuation_db": -93.5,
                        "status": "CALIBRATION_SYNCHRONIZED",
                    },
                ],
                "modulation_events": [],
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

    def get_status(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "cloak_id": data.get("cloak_id", "VBCL-HEISENBERG-EULER-01"),
            "critical_schwinger_field_tesla": data.get("critical_schwinger_field_tesla", 4.41e9),
            "vacuum_birefringence_delta_n": data.get("vacuum_birefringence_delta_n", 3.65e-10),
            "radar_cross_section_attenuation_db": data.get("radar_cross_section_attenuation_db", -98.5),
            "gamma_absorption_polarization_pct": data.get("gamma_absorption_polarization_pct", 99.9998),
            "active_cloak_nodes": data.get("active_cloak_nodes", len(data.get("cloak_nodes", []))),
            "last_polarization_cycle": data.get("last_polarization_cycle", datetime.now(timezone.utc).isoformat()),
        }

    def list_nodes(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("cloak_nodes", [])

    def modulate_polarization(
        self,
        node_id: str,
        target_field_tesla: float = 2.6e9,
        delta_n: float = 4.1e-10,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        nodes = data.get("cloak_nodes", [])

        node_match = None
        for n in nodes:
            if n["node_id"] == node_id:
                node_match = n
                break

        if not node_match:
            node_match = {
                "node_id": node_id,
                "node_name": f"Dynamic Cloak Node {node_id}",
                "magnetic_field_tesla": target_field_tesla,
                "optical_depth_warping": 4.5e-8,
                "attenuation_db": -101.5,
                "status": "VACUUM_POLARIZATION_LOCKED",
            }
            nodes.append(node_match)

        node_match["magnetic_field_tesla"] = target_field_tesla
        node_match["status"] = "VACUUM_POLARIZATION_LOCKED"

        event = {
            "event_id": f"VBCL-MOD-{len(data.get('modulation_events', [])) + 1:04d}",
            "node_id": node_id,
            "target_field_tesla": target_field_tesla,
            "delta_n_achieved": delta_n,
            "attenuation_achieved_db": -105.8,
            "status": "VACUUM_POLARIZATION_MODULATED",
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }

        data.setdefault("modulation_events", []).append(event)
        data["last_polarization_cycle"] = datetime.now(timezone.utc).isoformat()
        self._write_ledger(data)
        return event
