from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class CalabiYauRecord:
    manifold_id: str
    c1_vanishes: bool
    ricci_flat_metric: bool


class YauCalabiRicciFlatFirewall:
    def __init__(self) -> None:
        self._manifolds: Dict[str, CalabiYauRecord] = {
            "cy-quintic-3fold": CalabiYauRecord("cy-quintic-3fold", True, True),
            "cy-k3-surface": CalabiYauRecord("cy-k3-surface", True, True),
            "cy-sextic-4fold": CalabiYauRecord("cy-sextic-4fold", True, True),
        }
        self._evaluations = 0

    def list_manifolds(self) -> List[Dict]:
        return [asdict(m) for m in self._manifolds.values()]

    def evaluate_metric(self, manifold_id: str, c1_vanishes: bool) -> Dict:
        self._evaluations += 1
        ricci_flat = c1_vanishes
        self._manifolds[manifold_id] = CalabiYauRecord(
            manifold_id=manifold_id,
            c1_vanishes=c1_vanishes,
            ricci_flat_metric=ricci_flat,
        )
        return {
            "manifold_id": manifold_id,
            "c1_vanishes": c1_vanishes,
            "ricci_flat_metric": ricci_flat,
            "status": "RICCI_FLAT_SEALED" if ricci_flat else "NON_ZERO_C1",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_manifolds": len(self._manifolds),
            "ricci_flat_count": sum(
                1 for m in self._manifolds.values() if m.ricci_flat_metric
            ),
            "evaluations": self._evaluations,
        }


_instance = YauCalabiRicciFlatFirewall()


def get_yau_calabi_firewall() -> YauCalabiRicciFlatFirewall:
    return _instance
