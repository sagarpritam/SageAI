from __future__ import annotations

from typing import Any, Dict, List


class BchmFiniteGenerationBarrier:
    """Capability 270: Birkar-Cascini-Hacon-McKernan Canonical Ring Finite Generation Barrier."""

    def __init__(self) -> None:
        self._rings: List[Dict[str, Any]] = [
            {
                "id": "bchm-canonical-ring-r-x",
                "name": "BCHM Finitely Generated Canonical Ring R(X, K_X)",
                "generators": 32,
                "barrier_energy_pev": 7_525_000_000_000.0,
                "status": "ACTIVE",
            },
            {
                "id": "bchm-bab-boundedness",
                "name": "Birkar BAB Boundedness of Fano Varieties",
                "generators": 48,
                "barrier_energy_pev": 7_540_000_000_000.0,
                "status": "ACTIVE",
            },
        ]
        self._evaluations = 0

    def list_rings(self) -> Dict[str, Any]:
        return {
            "capability": "270",
            "module": "bchm_finite_generation_barrier",
            "rings": self._rings,
            "total": len(self._rings),
        }

    def evaluate_bchm(self, payload: Dict[str, Any] | None = None) -> Dict[str, Any]:
        self._evaluations += 1
        req = payload or {}
        rid = str(req.get("ring_id") or "bchm-canonical-ring-r-x")
        selected = next((r for r in self._rings if r["id"] == rid), self._rings[0])
        return {
            "status": "BCHM_FINITE_GEN_LOCKED",
            "capability": "270",
            "ring_id": selected["id"],
            "generators": selected["generators"],
            "barrier_energy_pev": selected["barrier_energy_pev"],
            "evaluations": self._evaluations,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "capability": "270",
            "status": "BCHM_FINITE_GEN_ACTIVE",
            "rings_count": len(self._rings),
            "evaluations": self._evaluations,
            "nominal_barrier_pev": 7_525_000_000_000.0,
        }


bchm_finite_generation_barrier = BchmFiniteGenerationBarrier()
