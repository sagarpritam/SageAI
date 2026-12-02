from __future__ import annotations

from typing import Any, Dict, List


class TianMabuchiKEnergyBarrier:
    """Capability 282: Tian-Mabuchi K-Energy Properness & Ding Functional Barrier."""

    def __init__(self) -> None:
        self._functionals: List[Dict[str, Any]] = [
            {
                "id": "tm-mabuchi-k-energy",
                "name": "Mabuchi K-Energy Properness",
                "coercive_slope": 0.92,
                "barrier_energy_pev": 8_425_000_000_000.0,
                "status": "ACTIVE",
            },
            {
                "id": "tm-ding-functional",
                "name": "Ding Functional Geodesic Convexity",
                "coercive_slope": 1.05,
                "barrier_energy_pev": 8_440_000_000_000.0,
                "status": "ACTIVE",
            },
        ]
        self._evaluations = 0

    def list_functionals(self) -> Dict[str, Any]:
        return {
            "capability": "282",
            "module": "tian_mabuchi_k_energy_barrier",
            "functionals": self._functionals,
            "total": len(self._functionals),
        }

    def evaluate_k_energy(
        self, payload: Dict[str, Any] | None = None
    ) -> Dict[str, Any]:
        self._evaluations += 1
        req = payload or {}
        fid = str(req.get("functional_id") or "tm-mabuchi-k-energy")
        selected = next(
            (f for f in self._functionals if f["id"] == fid), self._functionals[0]
        )
        return {
            "status": "TIAN_MABUCHI_LOCKED",
            "capability": "282",
            "functional_id": selected["id"],
            "coercive_slope": selected["coercive_slope"],
            "barrier_energy_pev": selected["barrier_energy_pev"],
            "evaluations": self._evaluations,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "capability": "282",
            "status": "TIAN_MABUCHI_ACTIVE",
            "functionals_count": len(self._functionals),
            "evaluations": self._evaluations,
            "nominal_barrier_pev": 8_425_000_000_000.0,
        }


tian_mabuchi_k_energy_barrier = TianMabuchiKEnergyBarrier()
