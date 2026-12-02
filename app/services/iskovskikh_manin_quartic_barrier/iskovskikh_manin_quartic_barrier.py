from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class QuarticRecord:
    quartic_id: str
    degree: int
    birational_aut_finite: bool
    non_rational: bool


class IskovskikhManinQuarticBarrier:
    def __init__(self) -> None:
        self._quartics: Dict[str, QuarticRecord] = {
            "smooth-quartic-3fold": QuarticRecord(
                "smooth-quartic-3fold", 4, True, True
            ),
            "weighted-quartic-3fold": QuarticRecord(
                "weighted-quartic-3fold", 4, True, True
            ),
            "fano-index1-deg4": QuarticRecord("fano-index1-deg4", 4, True, True),
        }
        self._evaluations = 0

    def list_quartics(self) -> List[Dict]:
        return [asdict(q) for q in self._quartics.values()]

    def evaluate_quartic(self, quartic_id: str, degree: int) -> Dict:
        self._evaluations += 1
        non_rational = degree >= 4
        self._quartics[quartic_id] = QuarticRecord(
            quartic_id=quartic_id,
            degree=degree,
            birational_aut_finite=non_rational,
            non_rational=non_rational,
        )
        return {
            "quartic_id": quartic_id,
            "degree": degree,
            "birational_aut_finite": non_rational,
            "non_rational": non_rational,
            "status": "NON_RATIONAL_SEALED" if non_rational else "RATIONALITY_LEAK",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_quartics": len(self._quartics),
            "non_rational_quartics": sum(
                1 for q in self._quartics.values() if q.non_rational
            ),
            "evaluations": self._evaluations,
        }


_instance = IskovskikhManinQuarticBarrier()


def get_iskovskikh_manin_barrier() -> IskovskikhManinQuarticBarrier:
    return _instance
