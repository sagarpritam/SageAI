"""
Option B Wave 46: Sovereign Planetary Superconducting Exciton-Polariton Supergrid.
Synchronizes high-density macroscopic exciton-polariton Bose-Einstein condensate (BEC) arrays,
dissipationless microcavity polariton trunks, and orbital optical parametric oscillator power rings.
"""

import math
import time
from typing import Any, Dict, List


class PolaritonBECSupergrid:
    """Sovereign Planetary Superconducting Exciton-Polariton Supergrid (Option B Wave 46)."""

    def __init__(self) -> None:
        self._arrays: Dict[str, Dict[str, Any]] = {
            "POLARITON-BEC-ARRAY-01": {
                "array_id": "POLARITON-BEC-ARRAY-01",
                "classification": "Perovskite Microcavity Exciton-Polariton Macroscopic BEC Baseload Harvester",
                "condensate_density_cm2": 4.8e14,
                "rabi_splitting_mev": 110.0,
                "base_output_gw": 524.4,
                "base_efficiency_pct": 98.88,
                "status": "POLARITON_SUPERGRID_OPTIMAL",
            },
            "POLARITON-CONDENSATE-HVDC-02": {
                "array_id": "POLARITON-CONDENSATE-HVDC-02",
                "classification": "Trans-Continental Dissipationless Polariton Superfluid HVDC Conduit",
                "condensate_density_cm2": 7.2e14,
                "rabi_splitting_mev": 145.0,
                "base_output_gw": 782.6,
                "base_efficiency_pct": 99.32,
                "status": "POLARITON_SUPERGRID_OPTIMAL",
            },
            "POLARITON-ORBITAL-RING-03": {
                "array_id": "POLARITON-ORBITAL-RING-03",
                "classification": "Geosynchronous Optical Parametric Polariton Power Rectification Ring",
                "condensate_density_cm2": 9.6e14,
                "rabi_splitting_mev": 180.0,
                "base_output_gw": 1180.5,
                "base_efficiency_pct": 99.72,
                "status": "POLARITON_SUPERGRID_OPTIMAL",
            },
        }
        self._harvest_history: List[Dict[str, Any]] = []

    def get_arrays(self) -> List[Dict[str, Any]]:
        """Return registered exciton-polariton BEC power arrays."""
        return list(self._arrays.values())

    def get_array(self, array_id: str) -> Dict[str, Any]:
        """Return a single exciton-polariton array configuration by ID."""
        if array_id not in self._arrays:
            raise ValueError(f"Polariton BEC array '{array_id}' not found.")
        return self._arrays[array_id]

    def harvest_polariton_power(
        self,
        array_id: str,
        condensate_density: float = 4.8e14,
        detuning_mev: float = 0.0,
        pump_power_mw: float = 350.0,
    ) -> Dict[str, Any]:
        """
        Harvest clean gigawatt energy via non-equilibrium exciton-polariton condensation,
        guaranteeing zero carbon emissions and zero radioactive waste.
        """
        arr = self.get_array(array_id)

        density = max(1.0e13, min(float(condensate_density), 1.0e16))
        detuning = max(-50.0, min(float(detuning_mev), 50.0))
        pump = max(50.0, min(float(pump_power_mw), 1000.0))

        density_scale = math.log10(density / 1.0e14 + 1.0)
        output_gw = round(
            arr["base_output_gw"]
            * (1.0 + 0.12 * density_scale)
            * (1.0 - 0.002 * abs(detuning))
            * (pump / 350.0) ** 0.15,
            2,
        )
        efficiency_pct = round(
            min(
                99.98,
                arr["base_efficiency_pct"]
                + 0.18 * math.tanh(density / 5.0e14)
                - 0.001 * abs(detuning),
            ),
            2,
        )

        telemetry = {
            "array_id": array_id,
            "classification": arr["classification"],
            "condensate_density_cm2": density,
            "detuning_mev": detuning,
            "pump_power_mw": pump,
            "net_power_output_gw": output_gw,
            "conversion_efficiency_pct": efficiency_pct,
            "polariton_superfluid_locked": True,
            "zero_fossil_carbon": True,
            "zero_fissile_waste": True,
            "status": "POLARITON_SUPERGRID_HARVESTED",
            "timestamp": time.time(),
        }

        self._harvest_history.append(telemetry)
        return telemetry

    def get_supergrid_metrics(self) -> Dict[str, Any]:
        """Return aggregate Exciton-Polariton Supergrid metrics."""
        return {
            "active_polariton_arrays": len(self._arrays),
            "total_polariton_harvests": len(self._harvest_history),
            "total_baseload_gw": sum(a["base_output_gw"] for a in self._arrays.values()),
            "grid_stability": "NOMINAL_SUPERFLUID",
            "capability": "Option B Wave 46 - Sovereign Planetary Superconducting Exciton-Polariton Supergrid",
        }


_polariton_bec_supergrid = PolaritonBECSupergrid()


def get_polariton_bec_supergrid() -> PolaritonBECSupergrid:
    return _polariton_bec_supergrid

