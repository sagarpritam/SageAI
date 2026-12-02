from __future__ import annotations

from typing import Any, Dict, List


class OkounkovPandharipandeGwBarrier:
    """Capability 261: Okounkov-Pandharipande Virasoro Constraints & GW/Hurwitz Barrier."""

    def __init__(self) -> None:
        self._correspondences: List[Dict[str, Any]] = [
            {
                "id": "op-gw-hurwitz-p1",
                "name": "GW/Hurwitz Correspondence on P^1",
                "virasoro_level": 24,
                "barrier_energy_pev": 6_850_000_000_000.0,
                "status": "ACTIVE",
            },
            {
                "id": "op-equivariant-gw-toric",
                "name": "Equivariant GW Virasoro Constraint",
                "virasoro_level": 32,
                "barrier_energy_pev": 6_865_000_000_000.0,
                "status": "ACTIVE",
            },
        ]
        self._evaluations = 0

    def list_correspondences(self) -> Dict[str, Any]:
        return {
            "capability": "261",
            "module": "okounkov_pandharipande_gw_barrier",
            "correspondences": self._correspondences,
            "total": len(self._correspondences),
        }

    def evaluate_gw_hurwitz(
        self, payload: Dict[str, Any] | None = None
    ) -> Dict[str, Any]:
        self._evaluations += 1
        req = payload or {}
        cid = str(req.get("correspondence_id") or "op-gw-hurwitz-p1")
        selected = next(
            (c for c in self._correspondences if c["id"] == cid),
            self._correspondences[0],
        )
        return {
            "status": "OKOUNOV_PANDHARIPANDE_LOCKED",
            "capability": "261",
            "correspondence_id": selected["id"],
            "virasoro_level": selected["virasoro_level"],
            "barrier_energy_pev": selected["barrier_energy_pev"],
            "evaluations": self._evaluations,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "capability": "261",
            "status": "OKOUNOV_PANDHARIPANDE_ACTIVE",
            "correspondences_count": len(self._correspondences),
            "evaluations": self._evaluations,
            "nominal_barrier_pev": 6_850_000_000_000.0,
        }


okounkov_pandharipande_gw_barrier = OkounkovPandharipandeGwBarrier()
