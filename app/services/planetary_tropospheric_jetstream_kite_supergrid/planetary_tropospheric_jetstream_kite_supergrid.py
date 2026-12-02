from __future__ import annotations

from typing import Any, Dict, List


class PlanetaryTroposphericJetstreamKiteSupergrid:
    """Option B Wave 86: Planetary Tropospheric Jetstream Kite Supergrid (12.680 GW nominal baseload)."""

    def __init__(self) -> None:
        self._kites: List[Dict[str, Any]] = [
            {
                "id": "jetstream-polar-front-north",
                "name": "Northern Polar-Front Jetstream Kite Wing",
                "altitude_km": 10.5,
                "output_gw": 6.440,
                "status": "ONLINE",
            },
            {
                "id": "jetstream-subtropical-south",
                "name": "Southern Subtropical Jetstream Kite Wing",
                "altitude_km": 11.2,
                "output_gw": 6.240,
                "status": "ONLINE",
            },
        ]
        self._dispatches = 0

    def list_kites(self) -> Dict[str, Any]:
        return {
            "wave": "86",
            "module": "planetary_tropospheric_jetstream_kite_supergrid",
            "kites": self._kites,
            "nominal_baseload_gw": 12.680,
        }

    def harvest_jetstream_kite_power(
        self, payload: Dict[str, Any] | None = None
    ) -> Dict[str, Any]:
        self._dispatches += 1
        req = payload or {}
        gain = float(req.get("aero_gain", 1.04))
        dispatched_gw = round(12.680 * gain, 3)
        return {
            "status": "JETSTREAM_KITE_POWER_DISPATCHED",
            "wave": "86",
            "nominal_baseload_gw": 12.680,
            "dispatched_gw": dispatched_gw,
            "grid_stability_pct": 99.999,
            "dispatches": self._dispatches,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "wave": "86",
            "status": "JETSTREAM_KITE_SUPERGRID_ACTIVE",
            "kites_count": len(self._kites),
            "nominal_baseload_gw": 12.680,
            "dispatches": self._dispatches,
        }


planetary_tropospheric_jetstream_kite_supergrid = (
    PlanetaryTroposphericJetstreamKiteSupergrid()
)
