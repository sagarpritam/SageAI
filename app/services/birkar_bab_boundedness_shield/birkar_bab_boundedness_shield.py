from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class FanoFamilyRecord:
    family_id: str
    dimension: int
    epsilon_lc: float
    complement_degree: int
    bounded: bool


class BirkarBabBoundednessShield:
    def __init__(self) -> None:
        self._families: Dict[str, FanoFamilyRecord] = {
            "fano-3fold-eps02": FanoFamilyRecord("fano-3fold-eps02", 3, 0.25, 12, True),
            "fano-4fold-eps01": FanoFamilyRecord("fano-4fold-eps01", 4, 0.12, 24, True),
            "fano-toric-deg6": FanoFamilyRecord("fano-toric-deg6", 3, 0.5, 6, True),
        }
        self._evaluations = 0

    def list_families(self) -> List[Dict]:
        return [asdict(f) for f in self._families.values()]

    def evaluate_bab(self, family_id: str, epsilon_lc: float, dimension: int) -> Dict:
        self._evaluations += 1
        bounded = epsilon_lc > 0.0 and dimension >= 1
        complement_degree = max(1, int(round(6 * dimension / max(epsilon_lc, 0.05))))
        self._families[family_id] = FanoFamilyRecord(
            family_id=family_id,
            dimension=dimension,
            epsilon_lc=round(epsilon_lc, 4),
            complement_degree=complement_degree,
            bounded=bounded,
        )
        return {
            "family_id": family_id,
            "dimension": dimension,
            "epsilon_lc": round(epsilon_lc, 4),
            "complement_degree": complement_degree,
            "bounded": bounded,
            "status": "BAB_BOUNDED" if bounded else "UNBOUNDED_REJECTED",
        }

    def get_metrics(self) -> Dict:
        bounded_count = sum(1 for f in self._families.values() if f.bounded)
        return {
            "total_families": len(self._families),
            "bounded_families": bounded_count,
            "evaluations": self._evaluations,
        }


_instance = BirkarBabBoundednessShield()


def get_birkar_bab_shield() -> BirkarBabBoundednessShield:
    return _instance
