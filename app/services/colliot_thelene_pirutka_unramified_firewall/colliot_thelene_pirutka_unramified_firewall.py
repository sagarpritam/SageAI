from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class UnramifiedRecord:
    family_id: str
    cohomology_degree: int
    unramified_obstruction: bool
    specialization_valid: bool


class ColliotThelenePirutkaUnramifiedFirewall:
    def __init__(self) -> None:
        self._families: Dict[str, UnramifiedRecord] = {
            "ct-pirutka-quartic": UnramifiedRecord("ct-pirutka-quartic", 2, True, True),
            "ct-pirutka-cyclic": UnramifiedRecord("ct-pirutka-cyclic", 3, True, True),
            "ct-pirutka-conic": UnramifiedRecord("ct-pirutka-conic", 2, True, True),
        }
        self._evaluations = 0

    def list_families(self) -> List[Dict]:
        return [asdict(f) for f in self._families.values()]

    def evaluate_unramified(self, family_id: str, cohomology_degree: int) -> Dict:
        self._evaluations += 1
        obstruction = cohomology_degree >= 2
        self._families[family_id] = UnramifiedRecord(
            family_id=family_id,
            cohomology_degree=cohomology_degree,
            unramified_obstruction=obstruction,
            specialization_valid=obstruction,
        )
        return {
            "family_id": family_id,
            "cohomology_degree": cohomology_degree,
            "unramified_obstruction": obstruction,
            "specialization_valid": obstruction,
            "status": "UNRAMIFIED_OBSTRUCTION_SEALED"
            if obstruction
            else "NO_OBSTRUCTION",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_families": len(self._families),
            "sealed_families": sum(
                1 for f in self._families.values() if f.unramified_obstruction
            ),
            "evaluations": self._evaluations,
        }


_instance = ColliotThelenePirutkaUnramifiedFirewall()


def get_ct_pirutka_firewall() -> ColliotThelenePirutkaUnramifiedFirewall:
    return _instance
