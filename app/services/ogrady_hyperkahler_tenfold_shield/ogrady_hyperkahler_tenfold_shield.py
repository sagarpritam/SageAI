from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class HyperkahlerRecord:
    manifold_id: str
    dimension: int
    b2_betti: int
    exceptional_hk: bool


class OgradyHyperkahlerTenfoldShield:
    def __init__(self) -> None:
        self._manifolds: Dict[str, HyperkahlerRecord] = {
            "og10-cubic-10fold": HyperkahlerRecord("og10-cubic-10fold", 10, 24, True),
            "og6-abelian-6fold": HyperkahlerRecord("og6-abelian-6fold", 6, 8, True),
            "og10-lsv-compact": HyperkahlerRecord("og10-lsv-compact", 10, 24, True),
        }
        self._evaluations = 0

    def list_manifolds(self) -> List[Dict]:
        return [asdict(m) for m in self._manifolds.values()]

    def evaluate_hk(self, manifold_id: str, dimension: int) -> Dict:
        self._evaluations += 1
        exceptional = dimension in (6, 10)
        b2 = 24 if dimension == 10 else (8 if dimension == 6 else 23)
        self._manifolds[manifold_id] = HyperkahlerRecord(
            manifold_id=manifold_id,
            dimension=dimension,
            b2_betti=b2,
            exceptional_hk=exceptional,
        )
        return {
            "manifold_id": manifold_id,
            "dimension": dimension,
            "b2_betti": b2,
            "exceptional_hk": exceptional,
            "status": "OGRADY_HK_SEALED" if exceptional else "STANDARD_HK_TYPE",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_manifolds": len(self._manifolds),
            "exceptional_count": sum(
                1 for m in self._manifolds.values() if m.exceptional_hk
            ),
            "evaluations": self._evaluations,
        }


_instance = OgradyHyperkahlerTenfoldShield()


def get_ogrady_hk_shield() -> OgradyHyperkahlerTenfoldShield:
    return _instance
