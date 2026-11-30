from __future__ import annotations

from typing import Any, Dict, List


class XuZhuangFiniteGenerationBarrier:
    """Capability 291: Xu-Zhuang Finite Generation of Associated Graded Rings Barrier."""

    def __init__(self) -> None:
        self._rings: List[Dict[str, Any]] = [
            {
                "id": "xz-graded-ring-gr-v",
                "name": "Associated Graded Ring gr_v(R) Finite Generation",
                "quasi_monomial": True,
                "barrier_energy_pev": 9_100_000_000_000.0,
                "status": "ACTIVE",
            },
            {
                "id": "xz-k-moduli-projectivity",
                "name": "Xu-Zhuang K-Moduli Projectivity",
                "quasi_monomial": True,
                "barrier_energy_pev": 9_115_000_000_000.0,
                "status": "ACTIVE",
            },
        ]
        self._evaluations = 0

    def list_rings(self) -> Dict[str, Any]:
        return {
            "capability": "291",
            "module": "xu_zhuang_finite_generation_barrier",
            "rings": self._rings,
            "total": len(self._rings),
        }

    def evaluate_fg(self, payload: Dict[str, Any] | None = None) -> Dict[str, Any]:
        self._evaluations += 1
        req = payload or {}
        rid = str(req.get("ring_id") or "xz-graded-ring-gr-v")
        selected = next((r for r in self._rings if r["id"] == rid), self._rings[0])
        return {
            "status": "XU_ZHUANG_FG_LOCKED",
            "capability": "291",
            "ring_id": selected["id"],
            "quasi_monomial": selected["quasi_monomial"],
            "barrier_energy_pev": selected["barrier_energy_pev"],
            "evaluations": self._evaluations,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "capability": "291",
            "status": "XU_ZHUANG_FG_ACTIVE",
            "rings_count": len(self._rings),
            "evaluations": self._evaluations,
            "nominal_barrier_pev": 9_100_000_000_000.0,
        }


xu_zhuang_finite_generation_barrier = XuZhuangFiniteGenerationBarrier()
