from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class LctChainRecord:
    chain_id: str
    dimension: int
    lct_value: float
    acc_satisfied: bool
    stabilized_step: int


class HaconMcKernanXuAccLctBarrier:
    def __init__(self) -> None:
        self._chains: Dict[str, LctChainRecord] = {
            "lct-chain-3d": LctChainRecord("lct-chain-3d", 3, 0.8333, True, 4),
            "lct-chain-4d": LctChainRecord("lct-chain-4d", 4, 0.6667, True, 6),
            "lct-chain-5d": LctChainRecord("lct-chain-5d", 5, 0.5, True, 8),
        }
        self._evaluations = 0

    def list_chains(self) -> List[Dict]:
        return [asdict(c) for c in self._chains.values()]

    def evaluate_acc(self, chain_id: str, dimension: int, lct_value: float) -> Dict:
        self._evaluations += 1
        acc_satisfied = 0.0 < lct_value <= 1.0 and dimension >= 1
        stabilized_step = max(1, dimension * 2 - int(lct_value * 3))
        self._chains[chain_id] = LctChainRecord(
            chain_id=chain_id,
            dimension=dimension,
            lct_value=round(lct_value, 4),
            acc_satisfied=acc_satisfied,
            stabilized_step=stabilized_step,
        )
        return {
            "chain_id": chain_id,
            "dimension": dimension,
            "lct_value": round(lct_value, 4),
            "acc_satisfied": acc_satisfied,
            "stabilized_step": stabilized_step,
            "status": "ACC_TERMINATED" if acc_satisfied else "NON_ACC_BLOCKED",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_chains": len(self._chains),
            "acc_satisfied_chains": sum(
                1 for c in self._chains.values() if c.acc_satisfied
            ),
            "evaluations": self._evaluations,
        }


_instance = HaconMcKernanXuAccLctBarrier()


def get_hmx_acc_barrier() -> HaconMcKernanXuAccLctBarrier:
    return _instance
