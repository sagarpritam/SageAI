from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class StabilityRecord:
    moduli_id: str
    mukai_vector_sq: int
    bridgeland_stable: bool


class BayerMacriBridgelandStabilityShield:
    def __init__(self) -> None:
        self._moduli: Dict[str, StabilityRecord] = {
            "bm-k3-hilb2": StabilityRecord("bm-k3-hilb2", 2, True),
            "bm-k3-og10": StabilityRecord("bm-k3-og10", 8, True),
            "bm-kuznetsov-d14": StabilityRecord("bm-kuznetsov-d14", 4, True),
        }
        self._evaluations = 0

    def list_moduli(self) -> List[Dict]:
        return [asdict(m) for m in self._moduli.values()]

    def evaluate_stability(self, moduli_id: str, mukai_vector_sq: int) -> Dict:
        self._evaluations += 1
        stable = mukai_vector_sq >= -2
        self._moduli[moduli_id] = StabilityRecord(
            moduli_id=moduli_id,
            mukai_vector_sq=mukai_vector_sq,
            bridgeland_stable=stable,
        )
        return {
            "moduli_id": moduli_id,
            "mukai_vector_sq": mukai_vector_sq,
            "bridgeland_stable": stable,
            "status": "BRIDGELAND_STABLE" if stable else "UNSTABLE_MUKAI",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_moduli": len(self._moduli),
            "stable_moduli": sum(
                1 for m in self._moduli.values() if m.bridgeland_stable
            ),
            "evaluations": self._evaluations,
        }


_instance = BayerMacriBridgelandStabilityShield()


def get_bayer_macri_shield() -> BayerMacriBridgelandStabilityShield:
    return _instance
