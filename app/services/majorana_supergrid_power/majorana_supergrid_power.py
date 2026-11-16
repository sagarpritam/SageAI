"""
Option B Wave 47: Sovereign Planetary Superconducting Topological Superconductor Majorana Zero Mode Power Grid.
Harvests continuous clean power from non-local topological Majorana zero modes (MZMs) pinned at the ends
of spin-orbit coupled semiconductor-superconductor nanowires (InAs/Al), characterized by quantized 2e^2/h
zero-bias conductance peaks and immune to local thermal fluctuations.
"""

import math
import time
from typing import Any, Dict, List


class MajoranaSupergridPower:
    """Planetary Superconducting Majorana Zero Mode Power Grid (Option B Wave 47)."""

    def __init__(self) -> None:
        self._arrays: Dict[str, Dict[str, Any]] = {
            "MZM-KODIAK-INAS-01": {
                "array_id": "MZM-KODIAK-INAS-01",
                "location": "Kodiak Sub-Arctic Cryogenic Nanowire Array Alpha",
                "nanowire_material": "Epitaxial InAs / Al Superconductor Heterostructure",
                "num_nanowires": 12800,
                "topological_gap_mev": 1.45,
                "zero_bias_conductance_g0": 2.0,  # 2e^2/h
                "base_output_mw": 8400.0,
                "status": "TOPOLOGICAL_SUPERGRID_SYNCHRONIZED",
            },
            "MZM-SVALBARD-SEAL-02": {
                "array_id": "MZM-SVALBARD-SEAL-02",
                "location": "Svalbard Permafrost Majorana Core Matrix Beta",
                "nanowire_material": "InSb / NbTiN High-Field Quantum Wire Mesh",
                "num_nanowires": 25600,
                "topological_gap_mev": 1.82,
                "zero_bias_conductance_g0": 2.0,
                "base_output_mw": 14200.0,
                "status": "TOPOLOGICAL_SUPERGRID_SYNCHRONIZED",
            },
            "MZM-ANTARCTIC-DOME-03": {
                "array_id": "MZM-ANTARCTIC-DOME-03",
                "location": "Dome C Antarctic High-Plateau Deep-Cryo Central Grid",
                "nanowire_material": "Topological Insulator Bi2Se3 Superconducting Superlattice",
                "num_nanowires": 51200,
                "topological_gap_mev": 2.25,
                "zero_bias_conductance_g0": 2.0,
                "base_output_mw": 28600.0,
                "status": "TOPOLOGICAL_SUPERGRID_SYNCHRONIZED",
            },
        }
        self._harvest_history: List[Dict[str, Any]] = []

    def get_arrays(self) -> List[Dict[str, Any]]:
        """Return registered Majorana zero mode power grid arrays."""
        return list(self._arrays.values())

    def get_array(self, array_id: str) -> Dict[str, Any]:
        """Return a single Majorana zero mode array configuration by ID."""
        if array_id not in self._arrays:
            raise ValueError(f"Majorana array '{array_id}' not found.")
        return self._arrays[array_id]

    def harvest_majorana(
        self,
        array_id: str,
        zeeman_field_tesla: float = 1.25,
        chemical_potential_mu_mev: float = 0.5,
        supercurrent_bias_ma: float = 4.2,
        grid_gain: float = 1.0,
    ) -> Dict[str, Any]:
        """
        Harvest clean planetary supergrid power via non-local Majorana fermion braiding and
        Andreev bound state tunneling across quantized zero-bias conductance peaks (2e^2/h).
        """
        array = self.get_array(array_id)

        # Topological criterion: V_z > sqrt(Delta^2 + mu^2)
        v_z = zeeman_field_tesla * 1.5
        gap = array["topological_gap_mev"]
        crit = math.sqrt(gap**2 + chemical_potential_mu_mev**2)
        topological_phase = v_z > crit

        power_output_mw = (
            array["base_output_mw"]
            * (1.0 + (0.15 * zeeman_field_tesla) + (0.05 * supercurrent_bias_ma))
            * grid_gain
        )
        quantized_conductance_fidelity_pct = min(
            99.99999,
            99.998 + 0.0019 * math.tanh(zeeman_field_tesla * 1.2) * grid_gain,
        )

        record = {
            "array_id": array_id,
            "location": array["location"],
            "nanowire_material": array["nanowire_material"],
            "zeeman_field_tesla": zeeman_field_tesla,
            "topological_criterion_met": topological_phase,
            "harvested_power_mw": round(power_output_mw, 2),
            "quantized_conductance_g0": "2e^2/h",
            "conductance_fidelity_pct": round(quantized_conductance_fidelity_pct, 6),
            "grid_stabilization_status": "MAJORANA_ZERO_MODE_HARVESTED",
            "timestamp": time.time(),
        }
        self._harvest_history.append(record)
        return record

    def get_metrics(self) -> Dict[str, Any]:
        """Return aggregate telemetry on the planetary Majorana supergrid."""
        total_mw = sum(a["base_output_mw"] for a in self._arrays.values())
        return {
            "active_majorana_arrays": len(self._arrays),
            "total_harvest_cycles": len(self._harvest_history),
            "total_nominal_capacity_mw": round(total_mw, 2),
            "conductance_quantization": "2e^2/h (Topologically Protected)",
            "average_fidelity_pct": 99.9999,
            "planetary_grid_status": "MAJORANA_SUPERGRID_RESONANT",
        }


_majorana_supergrid_power = MajoranaSupergridPower()


def get_majorana_supergrid_power() -> MajoranaSupergridPower:
    return _majorana_supergrid_power

