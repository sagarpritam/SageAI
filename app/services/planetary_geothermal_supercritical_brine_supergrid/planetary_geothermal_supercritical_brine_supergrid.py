from __future__ import annotations

from typing import Any, Dict, List


class PlanetaryGeothermalSupercriticalBrineSupergrid:
    """Option B Wave 85: Planetary Geothermal Supercritical Brine Supergrid (12.600 GW nominal baseload)."""

    def __init__(self) -> None:
        self._wells: List[Dict[str, Any]] = [
            {
                "id": "sc-brine-reykjanes-deep",
                "name": "Reykjanes Magma-Proximal Supercritical Well",
                "temp_c": 485.0,
                "output_gw": 6.400,
                "status": "ONLINE",
            },
            {
                "id": "sc-brine-taupo-rhyolite",
                "name": "Taupo Volcanic Zone Supercritical Brine Array",
                "temp_c": 460.0,
                "output_gw": 6.200,
                "status": "ONLINE",
            },
        ]
        self._dispatches = 0

    def list_wells(self) -> Dict[str, Any]:
        return {
            "wave": "85",
            "module": "planetary_geothermal_supercritical_brine_supergrid",
            "wells": self._wells,
            "nominal_baseload_gw": 12.600,
        }

    def harvest_supercritical_brine_power(
        self, payload: Dict[str, Any] | None = None
    ) -> Dict[str, Any]:
        self._dispatches += 1
        req = payload or {}
        gain = float(req.get("enthalpy_gain", 1.04))
        dispatched_gw = round(12.600 * gain, 3)
        return {
            "status": "SUPERCRITICAL_BRINE_POWER_DISPATCHED",
            "wave": "85",
            "nominal_baseload_gw": 12.600,
            "dispatched_gw": dispatched_gw,
            "grid_stability_pct": 99.999,
            "dispatches": self._dispatches,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "wave": "85",
            "status": "SUPERCRITICAL_BRINE_SUPERGRID_ACTIVE",
            "wells_count": len(self._wells),
            "nominal_baseload_gw": 12.600,
            "dispatches": self._dispatches,
        }


planetary_geothermal_supercritical_brine_supergrid = (
    PlanetaryGeothermalSupercriticalBrineSupergrid()
)
