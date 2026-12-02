from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class HpdRecord:
    category_id: str
    lefschetz_length: int
    hpd_dual_exists: bool


class KuznetsovHomologicalProjectiveDualityShield:
    def __init__(self) -> None:
        self._categories: Dict[str, HpdRecord] = {
            "hpd-cubic-4fold": HpdRecord("hpd-cubic-4fold", 3, True),
            "hpd-grassmann-2-6": HpdRecord("hpd-grassmann-2-6", 6, True),
            "hpd-pfaffian-dual": HpdRecord("hpd-pfaffian-dual", 4, True),
        }
        self._evaluations = 0

    def list_categories(self) -> List[Dict]:
        return [asdict(c) for c in self._categories.values()]

    def evaluate_hpd(self, category_id: str, lefschetz_length: int) -> Dict:
        self._evaluations += 1
        dual_exists = lefschetz_length >= 1
        self._categories[category_id] = HpdRecord(
            category_id=category_id,
            lefschetz_length=lefschetz_length,
            hpd_dual_exists=dual_exists,
        )
        return {
            "category_id": category_id,
            "lefschetz_length": lefschetz_length,
            "hpd_dual_exists": dual_exists,
            "status": "HPD_DUAL_SEALED"
            if dual_exists
            else "NO_LEFSCHETZ_DECOMPOSITION",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_categories": len(self._categories),
            "sealed_categories": sum(
                1 for c in self._categories.values() if c.hpd_dual_exists
            ),
            "evaluations": self._evaluations,
        }


_instance = KuznetsovHomologicalProjectiveDualityShield()


def get_kuznetsov_hpd_shield() -> KuznetsovHomologicalProjectiveDualityShield:
    return _instance
