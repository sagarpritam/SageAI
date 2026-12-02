from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class RigidityRecord:
    variety_id: str
    dimension: int
    noether_fano_satisfied: bool
    birationally_rigid: bool


class CortiPukhlikovBirationalRigidityFirewall:
    def __init__(self) -> None:
        self._varieties: Dict[str, RigidityRecord] = {
            "quartic-3fold": RigidityRecord("quartic-3fold", 3, True, True),
            "quintic-4fold": RigidityRecord("quintic-4fold", 4, True, True),
            "fano-hypersurface-n": RigidityRecord("fano-hypersurface-n", 5, True, True),
        }
        self._evaluations = 0

    def list_varieties(self) -> List[Dict]:
        return [asdict(v) for v in self._varieties.values()]

    def evaluate_rigidity(
        self, variety_id: str, dimension: int, noether_fano_satisfied: bool
    ) -> Dict:
        self._evaluations += 1
        rigid = dimension >= 3 and noether_fano_satisfied
        self._varieties[variety_id] = RigidityRecord(
            variety_id=variety_id,
            dimension=dimension,
            noether_fano_satisfied=noether_fano_satisfied,
            birationally_rigid=rigid,
        )
        return {
            "variety_id": variety_id,
            "dimension": dimension,
            "noether_fano_satisfied": noether_fano_satisfied,
            "birationally_rigid": rigid,
            "status": "BIRATIONALLY_RIGID" if rigid else "SARKISOV_LINK_DETECTED",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_varieties": len(self._varieties),
            "rigid_varieties": sum(
                1 for v in self._varieties.values() if v.birationally_rigid
            ),
            "evaluations": self._evaluations,
        }


_instance = CortiPukhlikovBirationalRigidityFirewall()


def get_corti_rigidity_firewall() -> CortiPukhlikovBirationalRigidityFirewall:
    return _instance
