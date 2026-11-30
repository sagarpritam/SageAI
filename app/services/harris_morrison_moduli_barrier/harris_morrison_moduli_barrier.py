from __future__ import annotations

from typing import Any, Dict, List


class HarrisMorrisonModuliBarrier:
    """Capability 267: Harris-Morrison Moduli of Curves & Kodaira Dimension Barrier."""

    def __init__(self) -> None:
        self._moduli: List[Dict[str, Any]] = [
            {
                "id": "hm-mg-general-type",
                "name": "Deligne-Mumford M_bar_g (g >= 24)",
                "genus": 24,
                "barrier_energy_pev": 7_300_000_000_000.0,
                "status": "ACTIVE",
            },
            {
                "id": "hm-brill-noether-divisor",
                "name": "Brill-Noether & Gieseker-Petri Divisor",
                "genus": 28,
                "barrier_energy_pev": 7_315_000_000_000.0,
                "status": "ACTIVE",
            },
        ]
        self._evaluations = 0

    def list_moduli(self) -> Dict[str, Any]:
        return {
            "capability": "267",
            "module": "harris_morrison_moduli_barrier",
            "moduli": self._moduli,
            "total": len(self._moduli),
        }

    def evaluate_moduli(self, payload: Dict[str, Any] | None = None) -> Dict[str, Any]:
        self._evaluations += 1
        req = payload or {}
        mid = str(req.get("moduli_id") or "hm-mg-general-type")
        selected = next((m for m in self._moduli if m["id"] == mid), self._moduli[0])
        return {
            "status": "HARRIS_MORRISON_LOCKED",
            "capability": "267",
            "moduli_id": selected["id"],
            "genus": selected["genus"],
            "barrier_energy_pev": selected["barrier_energy_pev"],
            "evaluations": self._evaluations,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "capability": "267",
            "status": "HARRIS_MORRISON_ACTIVE",
            "moduli_count": len(self._moduli),
            "evaluations": self._evaluations,
            "nominal_barrier_pev": 7_300_000_000_000.0,
        }


harris_morrison_moduli_barrier = HarrisMorrisonModuliBarrier()
