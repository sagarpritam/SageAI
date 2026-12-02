from __future__ import annotations

from typing import Any, Dict, List


class PlanetaryPolarWindOutflowSupergrid:
    """Option B Wave 78: Planetary Polar Wind Outflow Supergrid (12.040 GW nominal baseload)."""

    def __init__(self) -> None:
        self._arrays: List[Dict[str, Any]] = [
            {
                "id": "polar-wind-north-cap",
                "name": "Arctic Polar Cap Ambipolar Outflow Collector",
                "altitude_km": 4200,
                "ion_flux_m2_s": 2.8e12,
                "output_gw": 6.120,
                "status": "ONLINE",
            },
            {
                "id": "polar-wind-south-cap",
                "name": "Antarctic Polar Cap O+ Beam Harvester",
                "altitude_km": 4450,
                "ion_flux_m2_s": 2.6e12,
                "output_gw": 5.920,
                "status": "ONLINE",
            },
        ]
        self._dispatches = 0

    def list_arrays(self) -> Dict[str, Any]:
        return {
            "wave": "78",
            "module": "planetary_polar_wind_outflow_supergrid",
            "arrays": self._arrays,
            "nominal_baseload_gw": 12.040,
        }

    def harvest_polar_wind_power(
        self, payload: Dict[str, Any] | None = None
    ) -> Dict[str, Any]:
        self._dispatches += 1
        req = payload or {}
        boost = float(req.get("ambipolar_gain", 1.04))
        dispatched_gw = round(12.040 * boost, 3)
        return {
            "status": "POLAR_WIND_POWER_DISPATCHED",
            "wave": "78",
            "nominal_baseload_gw": 12.040,
            "dispatched_gw": dispatched_gw,
            "grid_stability_pct": 99.999,
            "dispatches": self._dispatches,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "wave": "78",
            "status": "POLAR_WIND_SUPERGRID_ACTIVE",
            "arrays_count": len(self._arrays),
            "nominal_baseload_gw": 12.040,
            "dispatches": self._dispatches,
        }


planetary_polar_wind_outflow_supergrid = PlanetaryPolarWindOutflowSupergrid()
