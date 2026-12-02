from __future__ import annotations

from typing import Any, Dict, List


class PlanetaryMagnetotelluricTelluricCurrentSupergrid:
    """Option B Wave 80: Planetary Magnetotelluric Telluric Current Supergrid (12.200 GW nominal baseload)."""

    def __init__(self) -> None:
        self._grids: List[Dict[str, Any]] = [
            {
                "id": "telluric-shield-craton-north",
                "name": "Laurentian Shield Telluric Induction Grid",
                "conductivity_s_m": 0.14,
                "output_gw": 6.200,
                "status": "ONLINE",
            },
            {
                "id": "telluric-shield-craton-south",
                "name": "Gondwana Craton Telluric Induction Grid",
                "conductivity_s_m": 0.13,
                "output_gw": 6.000,
                "status": "ONLINE",
            },
        ]
        self._dispatches = 0

    def list_grids(self) -> Dict[str, Any]:
        return {
            "wave": "80",
            "module": "planetary_magnetotelluric_telluric_current_supergrid",
            "grids": self._grids,
            "nominal_baseload_gw": 12.200,
        }

    def harvest_telluric_power(
        self, payload: Dict[str, Any] | None = None
    ) -> Dict[str, Any]:
        self._dispatches += 1
        req = payload or {}
        gain = float(req.get("induction_gain", 1.04))
        dispatched_gw = round(12.200 * gain, 3)
        return {
            "status": "TELLURIC_POWER_DISPATCHED",
            "wave": "80",
            "nominal_baseload_gw": 12.200,
            "dispatched_gw": dispatched_gw,
            "grid_stability_pct": 99.999,
            "dispatches": self._dispatches,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "wave": "80",
            "status": "TELLURIC_SUPERGRID_ACTIVE",
            "grids_count": len(self._grids),
            "nominal_baseload_gw": 12.200,
            "dispatches": self._dispatches,
        }


planetary_magnetotelluric_telluric_current_supergrid = (
    PlanetaryMagnetotelluricTelluricCurrentSupergrid()
)
