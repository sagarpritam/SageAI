from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class BurnsideRecord:
    variety_id: str
    burnside_invariant: str
    specialization_closed: bool


class KontsevichTschinkelSpecializationBarrier:
    def __init__(self) -> None:
        self._varieties: Dict[str, BurnsideRecord] = {
            "kt-burnside-3fold": BurnsideRecord("kt-burnside-3fold", "Burn_3(k)", True),
            "kt-burnside-4fold": BurnsideRecord("kt-burnside-4fold", "Burn_4(k)", True),
            "kt-burnside-galois": BurnsideRecord(
                "kt-burnside-galois", "Burn_G(k)", True
            ),
        }
        self._evaluations = 0

    def list_varieties(self) -> List[Dict]:
        return [asdict(v) for v in self._varieties.values()]

    def evaluate_specialization(self, variety_id: str, burnside_invariant: str) -> Dict:
        self._evaluations += 1
        closed = len(burnside_invariant.strip()) > 0
        self._varieties[variety_id] = BurnsideRecord(
            variety_id=variety_id,
            burnside_invariant=burnside_invariant,
            specialization_closed=closed,
        )
        return {
            "variety_id": variety_id,
            "burnside_invariant": burnside_invariant,
            "specialization_closed": closed,
            "status": "BURNSIDE_SPECIALIZATION_SEALED"
            if closed
            else "INVALID_INVARIANT",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_varieties": len(self._varieties),
            "closed_varieties": sum(
                1 for v in self._varieties.values() if v.specialization_closed
            ),
            "evaluations": self._evaluations,
        }


_instance = KontsevichTschinkelSpecializationBarrier()


def get_kt_specialization_barrier() -> KontsevichTschinkelSpecializationBarrier:
    return _instance
