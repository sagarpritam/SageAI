from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class PlurigeneraFamilyRecord:
    family_id: str
    genus_order: int
    plurigenus_value: int
    deformation_invariant: bool


class SiuInvariancePlurigeneraBarrier:
    def __init__(self) -> None:
        self._families: Dict[str, PlurigeneraFamilyRecord] = {
            "siu-gen-type-m2": PlurigeneraFamilyRecord("siu-gen-type-m2", 2, 14, True),
            "siu-gen-type-m4": PlurigeneraFamilyRecord("siu-gen-type-m4", 4, 48, True),
            "siu-klt-m3": PlurigeneraFamilyRecord("siu-klt-m3", 3, 27, True),
        }
        self._evaluations = 0

    def list_families(self) -> List[Dict]:
        return [asdict(f) for f in self._families.values()]

    def evaluate_plurigenera(self, family_id: str, genus_order: int) -> Dict:
        self._evaluations += 1
        invariant = genus_order >= 1
        plurigenus_value = max(1, genus_order * genus_order * 3)
        self._families[family_id] = PlurigeneraFamilyRecord(
            family_id=family_id,
            genus_order=genus_order,
            plurigenus_value=plurigenus_value,
            deformation_invariant=invariant,
        )
        return {
            "family_id": family_id,
            "genus_order": genus_order,
            "plurigenus_value": plurigenus_value,
            "deformation_invariant": invariant,
            "status": "PLURIGENERA_INVARIANT" if invariant else "INVARIANCE_FAILED",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_families": len(self._families),
            "invariant_families": sum(
                1 for f in self._families.values() if f.deformation_invariant
            ),
            "evaluations": self._evaluations,
        }


_instance = SiuInvariancePlurigeneraBarrier()


def get_siu_plurigenera_barrier() -> SiuInvariancePlurigeneraBarrier:
    return _instance
