from __future__ import annotations

from typing import Any, Dict, List


class PlanetaryThermosphericTidalDynamoSupergrid:
    """Option B Wave 88: Planetary Thermospheric Tidal Dynamo Supergrid (12.840 GW nominal baseload)."""

    def __init__(self) -> None:
        self._dynamos: List[Dict[str, Any]] = [
            {
                "id": "thermo-tidal-diurnal-e-layer",
                "name": "Diurnal E-Layer Thermospheric Tidal Dynamo",
                "altitude_km": 115.0,
                "output_gw": 6.520,
                "status": "ONLINE",
            },
            {
                "id": "thermo-tidal-semidiurnal-f1",
                "name": "Semidiurnal F1-Layer Wind-Shear Dynamo",
                "altitude_km": 155.0,
                "output_gw": 6.320,
                "status": "ONLINE",
            },
        ]
        self._dispatches = 0

    def list_dynamos(self) -> Dict[str, Any]:
        return {
            "wave": "88",
            "module": "planetary_thermospheric_tidal_dynamo_supergrid",
            "dynamos": self._dynamos,
            "nominal_baseload_gw": 12.840,
        }

    def harvest_thermospheric_tidal_power(
        self, payload: Dict[str, Any] | None = None
    ) -> Dict[str, Any]:
        self._dispatches += 1
        req = payload or {}
        gain = float(req.get("tidal_gain", 1.04))
        dispatched_gw = round(12.840 * gain, 3)
        return {
            "status": "THERMOSPHERIC_TIDAL_POWER_DISPATCHED",
            "wave": "88",
            "nominal_baseload_gw": 12.840,
            "dispatched_gw": dispatched_gw,
            "grid_stability_pct": 99.999,
            "dispatches": self._dispatches,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "wave": "88",
            "status": "THERMOSPHERIC_TIDAL_SUPERGRID_ACTIVE",
            "dynamos_count": len(self._dynamos),
            "nominal_baseload_gw": 12.840,
            "dispatches": self._dispatches,
        }


planetary_thermospheric_tidal_dynamo_supergrid = (
    PlanetaryThermosphericTidalDynamoSupergrid()
)
