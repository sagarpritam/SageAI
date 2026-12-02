from __future__ import annotations

from typing import Any, Dict, List


class KollarMoriBirationalShield:
    """Capability 269: Kollar-Mori Minimal Model Program & Birational Contraction Shield."""

    def __init__(self) -> None:
        self._contractions: List[Dict[str, Any]] = [
            {
                "id": "km-mmp-extremal-ray",
                "name": "Cone Theorem Extremal Ray Contraction",
                "nef_threshold": 1.0,
                "shield_energy_pev": 7_450_000_000_000.0,
                "status": "ACTIVE",
            },
            {
                "id": "km-mori-fiber-space",
                "name": "Mori Fiber Space & Flip Termination",
                "nef_threshold": 1.5,
                "shield_energy_pev": 7_465_000_000_000.0,
                "status": "ACTIVE",
            },
        ]
        self._evaluations = 0

    def list_contractions(self) -> Dict[str, Any]:
        return {
            "capability": "269",
            "module": "kollar_mori_birational_shield",
            "contractions": self._contractions,
            "total": len(self._contractions),
        }

    def evaluate_mmp(self, payload: Dict[str, Any] | None = None) -> Dict[str, Any]:
        self._evaluations += 1
        req = payload or {}
        cid = str(req.get("contraction_id") or "km-mmp-extremal-ray")
        selected = next(
            (c for c in self._contractions if c["id"] == cid), self._contractions[0]
        )
        return {
            "status": "KOLLAR_MORI_MMP_LOCKED",
            "capability": "269",
            "contraction_id": selected["id"],
            "nef_threshold": selected["nef_threshold"],
            "shield_energy_pev": selected["shield_energy_pev"],
            "evaluations": self._evaluations,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "capability": "269",
            "status": "KOLLAR_MORI_MMP_ACTIVE",
            "contractions_count": len(self._contractions),
            "evaluations": self._evaluations,
            "nominal_shield_pev": 7_450_000_000_000.0,
        }


kollar_mori_birational_shield = KollarMoriBirationalShield()
