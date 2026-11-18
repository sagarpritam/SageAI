import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/security/wormhole_transit_ledger.json",
    )
)


class WormholeTransitPerimeterService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "perimeter_id": "wormhole-perimeter-gate-01",
                "status": "EINSTEIN_ROSEN_METRIC_TRANSIT_STABILIZED",
                "stabilization_mechanism": "Negative Exotic Mass Casimir Vacuum Torus Shielding",
                "throat_diameter_meters": 450.0,
                "exotic_matter_density_kg_m3": -4.8e18,
                "traversable_mass_flux_limit_kg_s": 1.2e12,
                "cauchy_horizon_stability_pct": 99.9998,
                "active_stabilized_macro_gates": 8,
                "ctc_causality_violation_margin_sigma": 14.8,
                "last_throat_stabilization_timestamp": datetime.now(timezone.utc).isoformat(),
                "gates": [],
                "stabilization_events": [],
            }
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_posture(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "perimeter_id": data.get("perimeter_id", "wormhole-perimeter-gate-01"),
            "status": data.get("status", "EINSTEIN_ROSEN_METRIC_TRANSIT_STABILIZED"),
            "stabilization_mechanism": data.get(
                "stabilization_mechanism",
                "Negative Exotic Mass Casimir Vacuum Torus Shielding",
            ),
            "throat_diameter_meters": data.get("throat_diameter_meters", 450.0),
            "exotic_matter_density_kg_m3": data.get("exotic_matter_density_kg_m3", -4.8e18),
            "traversable_mass_flux_limit_kg_s": data.get("traversable_mass_flux_limit_kg_s", 1.2e12),
            "cauchy_horizon_stability_pct": data.get("cauchy_horizon_stability_pct", 99.9998),
            "active_stabilized_macro_gates": data.get("active_stabilized_macro_gates", 8),
            "ctc_causality_violation_margin_sigma": data.get("ctc_causality_violation_margin_sigma", 14.8),
            "last_throat_stabilization_timestamp": data.get(
                "last_throat_stabilization_timestamp",
                datetime.now(timezone.utc).isoformat(),
            ),
            "gates_count": len(data.get("gates", [])),
            "recent_stabilizations": data.get("stabilization_events", [])[-5:],
        }

    def list_gates(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("gates", [])

    def stabilize_throat(
        self,
        gate_id: str = "gate-sol-centauri-nexus-01",
        exotic_mass_kg: float = 1.5e15,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        gates = data.get("gates", [])
        matched = next((g for g in gates if g.get("gate_id") == gate_id), None)
        gate_name = matched.get("name") if matched else "Sol-Alpha Centauri Transit Gate Alpha"
        endpoint = matched.get("endpoint_coordinates") if matched else "Alpha Centauri A Barycenter (4.37 ly)"
        radius = matched.get("throat_radius_m", 225.0) if matched else 225.0

        stabilization_id = f"wormhole-stab-{uuid.uuid4().hex[:8]}"
        timestamp = datetime.now(timezone.utc).isoformat()

        receipt = {
            "stabilization_id": stabilization_id,
            "gate_id": gate_id,
            "gate_name": gate_name,
            "endpoint_coordinates": endpoint,
            "throat_radius_m": float(radius),
            "exotic_mass_injected_kg": float(exotic_mass_kg),
            "cauchy_stability_pct": 99.9999,
            "transit_capacity_megatons_sec": 1200.0,
            "chronology_protection_status": "LOCKED_NO_CTC",
            "timestamp": timestamp,
            "status": "WORMHOLE_THROAT_STABILIZED",
            "success": True,
        }

        data["last_throat_stabilization_timestamp"] = timestamp
        if "stabilization_events" not in data:
            data["stabilization_events"] = []
        data["stabilization_events"].append(receipt)
        self._write_ledger(data)
        return receipt
