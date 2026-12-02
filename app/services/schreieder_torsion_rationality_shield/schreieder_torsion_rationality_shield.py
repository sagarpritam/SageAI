from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class SchreiederRecord:
    bundle_id: str
    dimension: int
    degree: int
    stably_non_rational: bool


class SchreiederTorsionRationalityShield:
    def __init__(self) -> None:
        self._bundles: Dict[str, SchreiederRecord] = {
            "schreieder-quadric-4fold": SchreiederRecord(
                "schreieder-quadric-4fold", 4, 8, True
            ),
            "schreieder-hypersurf-5": SchreiederRecord(
                "schreieder-hypersurf-5", 5, 10, True
            ),
            "schreieder-toric-6": SchreiederRecord("schreieder-toric-6", 6, 12, True),
        }
        self._evaluations = 0

    def list_bundles(self) -> List[Dict]:
        return [asdict(b) for b in self._bundles.values()]

    def evaluate_torsion(self, bundle_id: str, dimension: int, degree: int) -> Dict:
        self._evaluations += 1
        non_rational = degree >= dimension + 2 and dimension >= 3
        self._bundles[bundle_id] = SchreiederRecord(
            bundle_id=bundle_id,
            dimension=dimension,
            degree=degree,
            stably_non_rational=non_rational,
        )
        return {
            "bundle_id": bundle_id,
            "dimension": dimension,
            "degree": degree,
            "stably_non_rational": non_rational,
            "status": "SCHREIEDER_OBSTRUCTION_SEALED"
            if non_rational
            else "NO_OBSTRUCTION",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_bundles": len(self._bundles),
            "sealed_bundles": sum(
                1 for b in self._bundles.values() if b.stably_non_rational
            ),
            "evaluations": self._evaluations,
        }


_instance = SchreiederTorsionRationalityShield()


def get_schreieder_torsion_shield() -> SchreiederTorsionRationalityShield:
    return _instance
