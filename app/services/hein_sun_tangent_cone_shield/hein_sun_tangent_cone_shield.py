from __future__ import annotations

from typing import Any, Dict, List


class HeinSunTangentConeShield:
    """Capability 287: Hein-Sun Two-Step Degeneration & Tangent Cone Shield."""

    def __init__(self) -> None:
        self._cones: List[Dict[str, Any]] = [
            {
                "id": "hs-two-step-tangent",
                "name": "Hein-Sun Two-Step Degeneration W -> C",
                "cone_uniqueness": True,
                "shield_energy_pev": 8_800_000_000_000.0,
                "status": "ACTIVE",
            },
            {
                "id": "hs-calabi-yau-cylindrical",
                "name": "Calabi-Yau Cylindrical End Asymptotics",
                "cone_uniqueness": True,
                "shield_energy_pev": 8_815_000_000_000.0,
                "status": "ACTIVE",
            },
        ]
        self._evaluations = 0

    def list_cones(self) -> Dict[str, Any]:
        return {
            "capability": "287",
            "module": "hein_sun_tangent_cone_shield",
            "cones": self._cones,
            "total": len(self._cones),
        }

    def evaluate_tangent_cone(
        self, payload: Dict[str, Any] | None = None
    ) -> Dict[str, Any]:
        self._evaluations += 1
        req = payload or {}
        cid = str(req.get("cone_id") or "hs-two-step-tangent")
        selected = next((c for c in self._cones if c["id"] == cid), self._cones[0])
        return {
            "status": "HEIN_SUN_TANGENT_LOCKED",
            "capability": "287",
            "cone_id": selected["id"],
            "cone_uniqueness": selected["cone_uniqueness"],
            "shield_energy_pev": selected["shield_energy_pev"],
            "evaluations": self._evaluations,
        }

    def get_metrics(self) -> Dict[str, Any]:
        return {
            "capability": "287",
            "status": "HEIN_SUN_TANGENT_ACTIVE",
            "cones_count": len(self._cones),
            "evaluations": self._evaluations,
            "nominal_shield_pev": 8_800_000_000_000.0,
        }


hein_sun_tangent_cone_shield = HeinSunTangentConeShield()
