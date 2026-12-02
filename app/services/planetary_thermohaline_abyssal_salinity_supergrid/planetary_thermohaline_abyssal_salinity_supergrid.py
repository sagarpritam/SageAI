from __future__ import annotations

from typing import Any, Dict, List


class PlanetaryThermohalineAbyssalSalinitySupergrid:
    """Option B Wave 84: Planetary Thermohaline Abyssal Salinity Supergrid (12.520 GW nominal baseload)."""

    def __init__(self) -> None:
        self._cells: List[Dict[str, Any]] = [
            {
                "id": "abyssal-nadw-osmotic",
                "name": "North Atlantic Deep Water Osmotic Gradient Cell",
                "depth_m": 4200,
                "output_gw": 6.360,
                "status": "ONLINE",
            },
            {
                "id": "abyssal-aabw-osmotic",
                "name": "Antarctic Bottom Water Brine-Rejection Cell",
                "depth_m": 4800,
                "output_gw": 6.160,
                "status": "ONLINE",
            },
        ]
        self._dispatches = 0

    def list_cells(self) -> Dict[str, Any]:
        return {
            "wave": "84",
            "module": "planetary_thermohaline_abyssal_salinity_supergrid",
            "cells": self._cells,
            "nominal_baseload_gw": 12.520,
        }

    def harvest_abyssal_salinity_power(
        self, payload: Dict[str, Any] | None = None
    ) -> Dict[str, Any]:
        self._dispatches += 1
        req = payload or {}
        gain = float(req.get("osmotic_gain", 1.04))
        dispatched_gw = round(12.520 * gain, 3)
        return {
            "status": "ABYSSAL_SALINITY_POWER_DISPATCHED",
            "wave": "84",
            "nominal_baseload_gw": 12.520,
            "dispatched_gw": dispatched_gw,
            "grid_stability_pct": 99.999,
            "dispatches": self._dispatches,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "wave": "84",
            "status": "ABYSSAL_SALINITY_SUPERGRID_ACTIVE",
            "cells_count": len(self._cells),
            "nominal_baseload_gw": 12.520,
            "dispatches": self._dispatches,
        }


planetary_thermohaline_abyssal_salinity_supergrid = (
    PlanetaryThermohalineAbyssalSalinitySupergrid()
)
