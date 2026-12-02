from __future__ import annotations

from typing import Any, Dict, List


class PlanetaryIonosphericAlfvenResonatorSupergrid:
    """Option B Wave 79: Planetary Ionospheric Alfven Resonator Supergrid (12.120 GW nominal baseload)."""

    def __init__(self) -> None:
        self._resonators: List[Dict[str, Any]] = [
            {
                "id": "iar-f2-cavity-north",
                "name": "Northern F2-Layer Alfven Resonator Cavity",
                "frequency_hz": 2.45,
                "output_gw": 6.160,
                "status": "ONLINE",
            },
            {
                "id": "iar-f2-cavity-south",
                "name": "Southern F2-Layer Alfven Resonator Cavity",
                "frequency_hz": 2.38,
                "output_gw": 5.960,
                "status": "ONLINE",
            },
        ]
        self._dispatches = 0

    def list_resonators(self) -> Dict[str, Any]:
        return {
            "wave": "79",
            "module": "planetary_ionospheric_alfven_resonator_supergrid",
            "resonators": self._resonators,
            "nominal_baseload_gw": 12.120,
        }

    def harvest_iar_power(
        self, payload: Dict[str, Any] | None = None
    ) -> Dict[str, Any]:
        self._dispatches += 1
        req = payload or {}
        q_factor = float(req.get("q_factor_gain", 1.04))
        dispatched_gw = round(12.120 * q_factor, 3)
        return {
            "status": "IAR_POWER_DISPATCHED",
            "wave": "79",
            "nominal_baseload_gw": 12.120,
            "dispatched_gw": dispatched_gw,
            "grid_stability_pct": 99.999,
            "dispatches": self._dispatches,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "wave": "79",
            "status": "IAR_SUPERGRID_ACTIVE",
            "resonators_count": len(self._resonators),
            "nominal_baseload_gw": 12.120,
            "dispatches": self._dispatches,
        }


planetary_ionospheric_alfven_resonator_supergrid = (
    PlanetaryIonosphericAlfvenResonatorSupergrid()
)
