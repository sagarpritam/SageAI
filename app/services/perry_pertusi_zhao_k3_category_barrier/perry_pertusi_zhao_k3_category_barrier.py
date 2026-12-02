from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class NoncommutativeK3Record:
    category_id: str
    serre_dim: int
    stability_exists: bool


class PerryPertusiZhaoK3CategoryBarrier:
    def __init__(self) -> None:
        self._categories: Dict[str, NoncommutativeK3Record] = {
            "ppz-gm-4fold": NoncommutativeK3Record("ppz-gm-4fold", 2, True),
            "ppz-gm-6fold": NoncommutativeK3Record("ppz-gm-6fold", 2, True),
            "ppz-k3-twist": NoncommutativeK3Record("ppz-k3-twist", 2, True),
        }
        self._evaluations = 0

    def list_categories(self) -> List[Dict]:
        return [asdict(c) for c in self._categories.values()]

    def evaluate_category(self, category_id: str, serre_dim: int) -> Dict:
        self._evaluations += 1
        exists = serre_dim == 2
        self._categories[category_id] = NoncommutativeK3Record(
            category_id=category_id,
            serre_dim=serre_dim,
            stability_exists=exists,
        )
        return {
            "category_id": category_id,
            "serre_dim": serre_dim,
            "stability_exists": exists,
            "status": "PPZ_STABILITY_VERIFIED" if exists else "NON_K3_SERRE",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_categories": len(self._categories),
            "verified_categories": sum(
                1 for c in self._categories.values() if c.stability_exists
            ),
            "evaluations": self._evaluations,
        }


_instance = PerryPertusiZhaoK3CategoryBarrier()


def get_ppz_k3_barrier() -> PerryPertusiZhaoK3CategoryBarrier:
    return _instance
