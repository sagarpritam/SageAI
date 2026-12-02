from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class MonodromyRecord:
    orbit_id: str
    monodromy_group: str
    torelli_holds: bool


class MarkmanMonodromyTorelliFirewall:
    def __init__(self) -> None:
        self._orbits: Dict[str, MonodromyRecord] = {
            "markman-k3n": MonodromyRecord("markman-k3n", "O+(Lambda_K3n)", True),
            "markman-og10": MonodromyRecord("markman-og10", "O+(Lambda_OG10)", True),
            "markman-kum": MonodromyRecord("markman-kum", "W(Lambda_Kum)", True),
        }
        self._evaluations = 0

    def list_orbits(self) -> List[Dict]:
        return [asdict(o) for o in self._orbits.values()]

    def evaluate_torelli(self, orbit_id: str, monodromy_group: str) -> Dict:
        self._evaluations += 1
        holds = len(monodromy_group.strip()) > 0
        self._orbits[orbit_id] = MonodromyRecord(
            orbit_id=orbit_id,
            monodromy_group=monodromy_group,
            torelli_holds=holds,
        )
        return {
            "orbit_id": orbit_id,
            "monodromy_group": monodromy_group,
            "torelli_holds": holds,
            "status": "TORELLI_SEALED" if holds else "MONODROMY_INVALID",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_orbits": len(self._orbits),
            "sealed_orbits": sum(1 for o in self._orbits.values() if o.torelli_holds),
            "evaluations": self._evaluations,
        }


_instance = MarkmanMonodromyTorelliFirewall()


def get_markman_torelli_firewall() -> MarkmanMonodromyTorelliFirewall:
    return _instance
