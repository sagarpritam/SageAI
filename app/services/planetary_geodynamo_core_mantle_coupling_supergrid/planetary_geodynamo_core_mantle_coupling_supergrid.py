from __future__ import annotations

from typing import Any, Dict, List


class PlanetaryGeodynamoCoreMantleCouplingSupergrid:
    """Option B Wave 81: Planetary Geodynamo Core-Mantle Coupling Supergrid (12.280 GW nominal baseload)."""

    def __init__(self) -> None:
        self._couplers: List[Dict[str, Any]] = [
            {
                "id": "cmb-d-double-prime-pacific",
                "name": "Pacific LLSVP Core-Mantle Boundary Coupler",
                "depth_km": 2891,
                "output_gw": 6.240,
                "status": "ONLINE",
            },
            {
                "id": "cmb-d-double-prime-african",
                "name": "African LLSVP Core-Mantle Boundary Coupler",
                "depth_km": 2891,
                "output_gw": 6.040,
                "status": "ONLINE",
            },
        ]
        self._dispatches = 0

    def list_couplers(self) -> Dict[str, Any]:
        return {
            "wave": "81",
            "module": "planetary_geodynamo_core_mantle_coupling_supergrid",
            "couplers": self._couplers,
            "nominal_baseload_gw": 12.280,
        }

    def harvest_cmb_power(
        self, payload: Dict[str, Any] | None = None
    ) -> Dict[str, Any]:
        self._dispatches += 1
        req = payload or {}
        gain = float(req.get("torque_gain", 1.04))
        dispatched_gw = round(12.280 * gain, 3)
        return {
            "status": "CMB_COUPLING_POWER_DISPATCHED",
            "wave": "81",
            "nominal_baseload_gw": 12.280,
            "dispatched_gw": dispatched_gw,
            "grid_stability_pct": 99.999,
            "dispatches": self._dispatches,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "wave": "81",
            "status": "CMB_COUPLING_SUPERGRID_ACTIVE",
            "couplers_count": len(self._couplers),
            "nominal_baseload_gw": 12.280,
            "dispatches": self._dispatches,
        }


planetary_geodynamo_core_mantle_coupling_supergrid = (
    PlanetaryGeodynamoCoreMantleCouplingSupergrid()
)
