from __future__ import annotations

from typing import Any, Dict, List


class PlanetaryMagnetosphericPlasmasheetReconnectionSupergrid:
    """Option B Wave 90: Planetary Magnetospheric Plasmasheet Reconnection Supergrid (13.000 GW nominal baseload)."""

    def __init__(self) -> None:
        self._nodes: List[Dict[str, Any]] = [
            {
                "id": "plasmasheet-x-line-dawn",
                "name": "Dawn-Sector Plasmasheet X-Line Reconnection Node",
                "distance_re": 18.0,
                "output_gw": 6.600,
                "status": "ONLINE",
            },
            {
                "id": "plasmasheet-x-line-dusk",
                "name": "Dusk-Sector Plasmasheet X-Line Reconnection Node",
                "distance_re": 19.5,
                "output_gw": 6.400,
                "status": "ONLINE",
            },
        ]
        self._dispatches = 0

    def list_nodes(self) -> Dict[str, Any]:
        return {
            "wave": "90",
            "module": "planetary_magnetospheric_plasmasheet_reconnection_supergrid",
            "nodes": self._nodes,
            "nominal_baseload_gw": 13.000,
        }

    def harvest_plasmasheet_power(
        self, payload: Dict[str, Any] | None = None
    ) -> Dict[str, Any]:
        self._dispatches += 1
        req = payload or {}
        gain = float(req.get("reconnection_gain", 1.04))
        dispatched_gw = round(13.000 * gain, 3)
        return {
            "status": "PLASMASHEET_POWER_DISPATCHED",
            "wave": "90",
            "nominal_baseload_gw": 13.000,
            "dispatched_gw": dispatched_gw,
            "grid_stability_pct": 99.999,
            "dispatches": self._dispatches,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "wave": "90",
            "status": "PLASMASHEET_SUPERGRID_ACTIVE",
            "nodes_count": len(self._nodes),
            "nominal_baseload_gw": 13.000,
            "dispatches": self._dispatches,
        }


planetary_magnetospheric_plasmasheet_reconnection_supergrid = (
    PlanetaryMagnetosphericPlasmasheetReconnectionSupergrid()
)
