from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class RcFibrationRecord:
    fibration_id: str
    dimension: int
    pl_flip_depth: int
    rationally_connected: bool


class ShokurovRationalConnectednessShield:
    def __init__(self) -> None:
        self._fibrations: Dict[str, RcFibrationRecord] = {
            "shokurov-rc-3fold": RcFibrationRecord("shokurov-rc-3fold", 3, 2, True),
            "shokurov-rc-4fold": RcFibrationRecord("shokurov-rc-4fold", 4, 4, True),
            "shokurov-rc-conic": RcFibrationRecord("shokurov-rc-conic", 3, 1, True),
        }
        self._evaluations = 0

    def list_fibrations(self) -> List[Dict]:
        return [asdict(f) for f in self._fibrations.values()]

    def evaluate_rc(
        self, fibration_id: str, dimension: int, pl_flip_depth: int
    ) -> Dict:
        self._evaluations += 1
        rc = dimension >= 1 and pl_flip_depth >= 0
        self._fibrations[fibration_id] = RcFibrationRecord(
            fibration_id=fibration_id,
            dimension=dimension,
            pl_flip_depth=pl_flip_depth,
            rationally_connected=rc,
        )
        return {
            "fibration_id": fibration_id,
            "dimension": dimension,
            "pl_flip_depth": pl_flip_depth,
            "rationally_connected": rc,
            "status": "RC_VERIFIED" if rc else "RC_REJECTED",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_fibrations": len(self._fibrations),
            "rc_verified": sum(
                1 for f in self._fibrations.values() if f.rationally_connected
            ),
            "evaluations": self._evaluations,
        }


_instance = ShokurovRationalConnectednessShield()


def get_shokurov_rc_shield() -> ShokurovRationalConnectednessShield:
    return _instance
