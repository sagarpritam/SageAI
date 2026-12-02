from __future__ import annotations

from typing import Any, Dict, List


class PlanetaryMesosphericNoctilucentIceCapacitorSupergrid:
    """Option B Wave 87: Planetary Mesospheric Noctilucent Ice Capacitor Supergrid (12.760 GW nominal baseload)."""

    def __init__(self) -> None:
        self._capacitors: List[Dict[str, Any]] = [
            {
                "id": "nlc-arctic-mesopause",
                "name": "Arctic Mesopause Charged Ice-Crystal Capacitor",
                "altitude_km": 83.0,
                "output_gw": 6.480,
                "status": "ONLINE",
            },
            {
                "id": "nlc-antarctic-mesopause",
                "name": "Antarctic Mesopause Charged Ice-Crystal Capacitor",
                "altitude_km": 84.5,
                "output_gw": 6.280,
                "status": "ONLINE",
            },
        ]
        self._dispatches = 0

    def list_capacitors(self) -> Dict[str, Any]:
        return {
            "wave": "87",
            "module": "planetary_mesospheric_noctilucent_ice_capacitor_supergrid",
            "capacitors": self._capacitors,
            "nominal_baseload_gw": 12.760,
        }

    def harvest_noctilucent_power(
        self, payload: Dict[str, Any] | None = None
    ) -> Dict[str, Any]:
        self._dispatches += 1
        req = payload or {}
        gain = float(req.get("dielectric_gain", 1.04))
        dispatched_gw = round(12.760 * gain, 3)
        return {
            "status": "NOCTILUCENT_ICE_POWER_DISPATCHED",
            "wave": "87",
            "nominal_baseload_gw": 12.760,
            "dispatched_gw": dispatched_gw,
            "grid_stability_pct": 99.999,
            "dispatches": self._dispatches,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "wave": "87",
            "status": "NOCTILUCENT_ICE_SUPERGRID_ACTIVE",
            "capacitors_count": len(self._capacitors),
            "nominal_baseload_gw": 12.760,
            "dispatches": self._dispatches,
        }


planetary_mesospheric_noctilucent_ice_capacitor_supergrid = (
    PlanetaryMesosphericNoctilucentIceCapacitorSupergrid()
)
