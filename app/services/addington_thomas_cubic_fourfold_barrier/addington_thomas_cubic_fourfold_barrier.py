from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class CubicFourfoldRecord:
    fourfold_id: str
    discriminant_d: int
    k3_associated: bool


class AddingtonThomasCubicFourfoldBarrier:
    def __init__(self) -> None:
        self._fourfolds: Dict[str, CubicFourfoldRecord] = {
            "cubic-d14": CubicFourfoldRecord("cubic-d14", 14, True),
            "cubic-d26": CubicFourfoldRecord("cubic-d26", 26, True),
            "cubic-d38": CubicFourfoldRecord("cubic-d38", 38, True),
        }
        self._evaluations = 0

    def list_fourfolds(self) -> List[Dict]:
        return [asdict(f) for f in self._fourfolds.values()]

    def evaluate_k3(self, fourfold_id: str, discriminant_d: int) -> Dict:
        self._evaluations += 1
        k3_associated = discriminant_d > 6 and discriminant_d % 2 == 0
        self._fourfolds[fourfold_id] = CubicFourfoldRecord(
            fourfold_id=fourfold_id,
            discriminant_d=discriminant_d,
            k3_associated=k3_associated,
        )
        return {
            "fourfold_id": fourfold_id,
            "discriminant_d": discriminant_d,
            "k3_associated": k3_associated,
            "status": "K3_CATEGORY_VERIFIED" if k3_associated else "NON_K3_CUBIC",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_fourfolds": len(self._fourfolds),
            "k3_associated_count": sum(
                1 for f in self._fourfolds.values() if f.k3_associated
            ),
            "evaluations": self._evaluations,
        }


_instance = AddingtonThomasCubicFourfoldBarrier()


def get_addington_thomas_barrier() -> AddingtonThomasCubicFourfoldBarrier:
    return _instance
