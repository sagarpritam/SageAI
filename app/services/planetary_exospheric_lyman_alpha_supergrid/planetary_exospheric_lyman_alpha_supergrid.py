from __future__ import annotations

from typing import Any, Dict, List


class PlanetaryExosphericLymanAlphaSupergrid:
    """Option B Wave 89: Planetary Exospheric Lyman-Alpha Supergrid (12.920 GW nominal baseload)."""

    def __init__(self) -> None:
        self._collectors: List[Dict[str, Any]] = [
            {
                "id": "lyman-alpha-geocorona-sunlit",
                "name": "Sunlit Geocorona 121.6 nm Lyman-Alpha Collector",
                "altitude_km": 12000.0,
                "output_gw": 6.560,
                "status": "ONLINE",
            },
            {
                "id": "lyman-alpha-geocorona-nightside",
                "name": "Nightside Resonant H-Scattering Collector",
                "altitude_km": 14500.0,
                "output_gw": 6.360,
                "status": "ONLINE",
            },
        ]
        self._dispatches = 0

    def list_collectors(self) -> Dict[str, Any]:
        return {
            "wave": "89",
            "module": "planetary_exospheric_lyman_alpha_supergrid",
            "collectors": self._collectors,
            "nominal_baseload_gw": 12.920,
        }

    def harvest_lyman_alpha_power(
        self, payload: Dict[str, Any] | None = None
    ) -> Dict[str, Any]:
        self._dispatches += 1
        req = payload or {}
        gain = float(req.get("uv_gain", 1.04))
        dispatched_gw = round(12.920 * gain, 3)
        return {
            "status": "LYMAN_ALPHA_POWER_DISPATCHED",
            "wave": "89",
            "nominal_baseload_gw": 12.920,
            "dispatched_gw": dispatched_gw,
            "grid_stability_pct": 99.999,
            "dispatches": self._dispatches,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "wave": "89",
            "status": "LYMAN_ALPHA_SUPERGRID_ACTIVE",
            "collectors_count": len(self._collectors),
            "nominal_baseload_gw": 12.920,
            "dispatches": self._dispatches,
        }


planetary_exospheric_lyman_alpha_supergrid = PlanetaryExosphericLymanAlphaSupergrid()
