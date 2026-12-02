from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class Ch0VarietyRecord:
    variety_id: str
    dimension: int
    ch0_trivial: bool
    stably_non_rational: bool


class VoisinUniversalCh0TrivialityBarrier:
    def __init__(self) -> None:
        self._varieties: Dict[str, Ch0VarietyRecord] = {
            "voisin-double-solid": Ch0VarietyRecord(
                "voisin-double-solid", 3, False, True
            ),
            "voisin-quartic-3fold": Ch0VarietyRecord(
                "voisin-quartic-3fold", 3, False, True
            ),
            "voisin-cubic-4fold": Ch0VarietyRecord(
                "voisin-cubic-4fold", 4, False, True
            ),
        }
        self._evaluations = 0

    def list_varieties(self) -> List[Dict]:
        return [asdict(v) for v in self._varieties.values()]

    def evaluate_ch0(self, variety_id: str, dimension: int, ch0_trivial: bool) -> Dict:
        self._evaluations += 1
        stably_non_rational = not ch0_trivial and dimension >= 3
        self._varieties[variety_id] = Ch0VarietyRecord(
            variety_id=variety_id,
            dimension=dimension,
            ch0_trivial=ch0_trivial,
            stably_non_rational=stably_non_rational,
        )
        return {
            "variety_id": variety_id,
            "dimension": dimension,
            "ch0_trivial": ch0_trivial,
            "stably_non_rational": stably_non_rational,
            "status": "STABLY_NON_RATIONAL_SEALED"
            if stably_non_rational
            else "CH0_TRIVIAL_PASS",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_varieties": len(self._varieties),
            "stably_non_rational": sum(
                1 for v in self._varieties.values() if v.stably_non_rational
            ),
            "evaluations": self._evaluations,
        }


_instance = VoisinUniversalCh0TrivialityBarrier()


def get_voisin_ch0_barrier() -> VoisinUniversalCh0TrivialityBarrier:
    return _instance
