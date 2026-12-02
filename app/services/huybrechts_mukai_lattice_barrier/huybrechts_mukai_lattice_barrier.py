from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class MukaiLatticeRecord:
    surface_id: str
    rank: int
    hodge_isometry: bool


class HuybrechtsMukaiLatticeBarrier:
    def __init__(self) -> None:
        self._surfaces: Dict[str, MukaiLatticeRecord] = {
            "mukai-k3-quartic": MukaiLatticeRecord("mukai-k3-quartic", 24, True),
            "mukai-k3-double-plane": MukaiLatticeRecord(
                "mukai-k3-double-plane", 24, True
            ),
            "mukai-k3-twisted": MukaiLatticeRecord("mukai-k3-twisted", 24, True),
        }
        self._evaluations = 0

    def list_surfaces(self) -> List[Dict]:
        return [asdict(s) for s in self._surfaces.values()]

    def evaluate_mukai(self, surface_id: str, rank: int) -> Dict:
        self._evaluations += 1
        isometry = rank == 24
        self._surfaces[surface_id] = MukaiLatticeRecord(
            surface_id=surface_id,
            rank=rank,
            hodge_isometry=isometry,
        )
        return {
            "surface_id": surface_id,
            "rank": rank,
            "hodge_isometry": isometry,
            "status": "MUKAI_ISOMETRY_VERIFIED" if isometry else "RANK_MISMATCH",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_surfaces": len(self._surfaces),
            "isometry_verified": sum(
                1 for s in self._surfaces.values() if s.hodge_isometry
            ),
            "evaluations": self._evaluations,
        }


_instance = HuybrechtsMukaiLatticeBarrier()


def get_huybrechts_mukai_barrier() -> HuybrechtsMukaiLatticeBarrier:
    return _instance
