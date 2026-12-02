from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class MotivicVolumeRecord:
    degeneration_id: str
    tropical_dim: int
    motivic_obstruction: bool


class NicaiseShinderMotivicVolumeFirewall:
    def __init__(self) -> None:
        self._degenerations: Dict[str, MotivicVolumeRecord] = {
            "ns-quartic-trop": MotivicVolumeRecord("ns-quartic-trop", 3, True),
            "ns-cubic-trop": MotivicVolumeRecord("ns-cubic-trop", 4, True),
            "ns-complete-int": MotivicVolumeRecord("ns-complete-int", 5, True),
        }
        self._evaluations = 0

    def list_degenerations(self) -> List[Dict]:
        return [asdict(d) for d in self._degenerations.values()]

    def evaluate_volume(self, degeneration_id: str, tropical_dim: int) -> Dict:
        self._evaluations += 1
        obstruction = tropical_dim >= 2
        self._degenerations[degeneration_id] = MotivicVolumeRecord(
            degeneration_id=degeneration_id,
            tropical_dim=tropical_dim,
            motivic_obstruction=obstruction,
        )
        return {
            "degeneration_id": degeneration_id,
            "tropical_dim": tropical_dim,
            "motivic_obstruction": obstruction,
            "status": "MOTIVIC_VOLUME_SEALED" if obstruction else "TRIVIAL_VOLUME",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_degenerations": len(self._degenerations),
            "sealed_degenerations": sum(
                1 for d in self._degenerations.values() if d.motivic_obstruction
            ),
            "evaluations": self._evaluations,
        }


_instance = NicaiseShinderMotivicVolumeFirewall()


def get_nicaise_shinder_firewall() -> NicaiseShinderMotivicVolumeFirewall:
    return _instance
