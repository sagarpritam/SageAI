from __future__ import annotations

from typing import Any, Dict, List


class PlanetaryInnerCoreDifferentialSuperrotationSupergrid:
    """Option B Wave 82: Planetary Inner Core Differential Superrotation Supergrid (12.360 GW nominal baseload)."""

    def __init__(self) -> None:
        self._rotors: List[Dict[str, Any]] = [
            {
                "id": "icb-superrotation-east",
                "name": "Inner Core Boundary Eastward Superrotation Harvester",
                "depth_km": 5150,
                "output_gw": 6.280,
                "status": "ONLINE",
            },
            {
                "id": "icb-electromagnetic-torque",
                "name": "ICB Electromagnetic Torque Induction Array",
                "depth_km": 5150,
                "output_gw": 6.080,
                "status": "ONLINE",
            },
        ]
        self._dispatches = 0

    def list_rotors(self) -> Dict[str, Any]:
        return {
            "wave": "82",
            "module": "planetary_inner_core_differential_superrotation_supergrid",
            "rotors": self._rotors,
            "nominal_baseload_gw": 12.360,
        }

    def harvest_superrotation_power(
        self, payload: Dict[str, Any] | None = None
    ) -> Dict[str, Any]:
        self._dispatches += 1
        req = payload or {}
        gain = float(req.get("angular_gain", 1.04))
        dispatched_gw = round(12.360 * gain, 3)
        return {
            "status": "INNER_CORE_ROT_POWER_DISPATCHED",
            "wave": "82",
            "nominal_baseload_gw": 12.360,
            "dispatched_gw": dispatched_gw,
            "grid_stability_pct": 99.999,
            "dispatches": self._dispatches,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "wave": "82",
            "status": "INNER_CORE_ROT_SUPERGRID_ACTIVE",
            "rotors_count": len(self._rotors),
            "nominal_baseload_gw": 12.360,
            "dispatches": self._dispatches,
        }


planetary_inner_core_differential_superrotation_supergrid = (
    PlanetaryInnerCoreDifferentialSuperrotationSupergrid()
)
