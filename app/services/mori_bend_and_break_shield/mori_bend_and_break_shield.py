from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class ExtremalRayRecord:
    ray_id: str
    dimension: int
    length_bound: int
    rational_curve_exists: bool


class MoriBendAndBreakShield:
    def __init__(self) -> None:
        self._rays: Dict[str, ExtremalRayRecord] = {
            "mori-ray-3fold": ExtremalRayRecord("mori-ray-3fold", 3, 4, True),
            "mori-ray-4fold": ExtremalRayRecord("mori-ray-4fold", 4, 5, True),
            "mori-ray-fano": ExtremalRayRecord("mori-ray-fano", 3, 2, True),
        }
        self._evaluations = 0

    def list_rays(self) -> List[Dict]:
        return [asdict(r) for r in self._rays.values()]

    def evaluate_bend(self, ray_id: str, dimension: int) -> Dict:
        self._evaluations += 1
        exists = dimension >= 1
        length_bound = dimension + 1
        self._rays[ray_id] = ExtremalRayRecord(
            ray_id=ray_id,
            dimension=dimension,
            length_bound=length_bound,
            rational_curve_exists=exists,
        )
        return {
            "ray_id": ray_id,
            "dimension": dimension,
            "length_bound": length_bound,
            "rational_curve_exists": exists,
            "status": "EXTREMAL_RAY_CONTRACTED" if exists else "NO_RATIONAL_CURVE",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_rays": len(self._rays),
            "contracted_rays": sum(
                1 for r in self._rays.values() if r.rational_curve_exists
            ),
            "evaluations": self._evaluations,
        }


_instance = MoriBendAndBreakShield()


def get_mori_bend_shield() -> MoriBendAndBreakShield:
    return _instance
