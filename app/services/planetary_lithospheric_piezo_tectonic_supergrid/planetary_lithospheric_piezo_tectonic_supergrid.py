from __future__ import annotations

from typing import Any, Dict, List


class PlanetaryLithosphericPiezoTectonicSupergrid:
    """Option B Wave 83: Planetary Lithospheric Piezo-Tectonic Supergrid (12.440 GW nominal baseload)."""

    def __init__(self) -> None:
        self._arrays: List[Dict[str, Any]] = [
            {
                "id": "litho-piezo-ring-of-fire",
                "name": "Circum-Pacific Quartz-Piezo Stress Harvester",
                "stress_mpa": 185.0,
                "output_gw": 6.320,
                "status": "ONLINE",
            },
            {
                "id": "litho-piezo-alpine-himalayan",
                "name": "Alpine-Himalayan Tectonic Strain Array",
                "stress_mpa": 172.0,
                "output_gw": 6.120,
                "status": "ONLINE",
            },
        ]
        self._dispatches = 0

    def list_arrays(self) -> Dict[str, Any]:
        return {
            "wave": "83",
            "module": "planetary_lithospheric_piezo_tectonic_supergrid",
            "arrays": self._arrays,
            "nominal_baseload_gw": 12.440,
        }

    def harvest_litho_piezo_power(
        self, payload: Dict[str, Any] | None = None
    ) -> Dict[str, Any]:
        self._dispatches += 1
        req = payload or {}
        gain = float(req.get("strain_gain", 1.04))
        dispatched_gw = round(12.440 * gain, 3)
        return {
            "status": "LITHO_PIEZO_POWER_DISPATCHED",
            "wave": "83",
            "nominal_baseload_gw": 12.440,
            "dispatched_gw": dispatched_gw,
            "grid_stability_pct": 99.999,
            "dispatches": self._dispatches,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "wave": "83",
            "status": "LITHO_PIEZO_SUPERGRID_ACTIVE",
            "arrays_count": len(self._arrays),
            "nominal_baseload_gw": 12.440,
            "dispatches": self._dispatches,
        }


planetary_lithospheric_piezo_tectonic_supergrid = (
    PlanetaryLithosphericPiezoTectonicSupergrid()
)
