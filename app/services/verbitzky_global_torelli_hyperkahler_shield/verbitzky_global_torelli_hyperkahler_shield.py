from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class TorelliTeichmullerRecord:
    manifold_id: str
    teichmuller_component: str
    global_torelli_holds: bool


class VerbitskyGlobalTorelliHyperkahlerShield:
    def __init__(self) -> None:
        self._manifolds: Dict[str, TorelliTeichmullerRecord] = {
            "verbitsky-k3n": TorelliTeichmullerRecord(
                "verbitsky-k3n", "Teich_bir_0", True
            ),
            "verbitsky-og10": TorelliTeichmullerRecord(
                "verbitsky-og10", "Teich_bir_0", True
            ),
            "verbitsky-kum2": TorelliTeichmullerRecord(
                "verbitsky-kum2", "Teich_bir_0", True
            ),
        }
        self._evaluations = 0

    def list_manifolds(self) -> List[Dict]:
        return [asdict(m) for m in self._manifolds.values()]

    def evaluate_torelli(self, manifold_id: str, teichmuller_component: str) -> Dict:
        self._evaluations += 1
        holds = len(teichmuller_component.strip()) > 0
        self._manifolds[manifold_id] = TorelliTeichmullerRecord(
            manifold_id=manifold_id,
            teichmuller_component=teichmuller_component,
            global_torelli_holds=holds,
        )
        return {
            "manifold_id": manifold_id,
            "teichmuller_component": teichmuller_component,
            "global_torelli_holds": holds,
            "status": "GLOBAL_TORELLI_SEALED" if holds else "TEICHMULLER_INVALID",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_manifolds": len(self._manifolds),
            "sealed_manifolds": sum(
                1 for m in self._manifolds.values() if m.global_torelli_holds
            ),
            "evaluations": self._evaluations,
        }


_instance = VerbitskyGlobalTorelliHyperkahlerShield()


def get_verbitsky_torelli_shield() -> VerbitskyGlobalTorelliHyperkahlerShield:
    return _instance
