from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class BrauerTorsionRecord:
    bundle_id: str
    torsion_order: int
    h3_z_torsion: int
    non_rational_unirational: bool


class ArtinMumfordBrauerTorsionShield:
    def __init__(self) -> None:
        self._bundles: Dict[str, BrauerTorsionRecord] = {
            "artin-mumford-conic": BrauerTorsionRecord(
                "artin-mumford-conic", 2, 1, True
            ),
            "double-solid-torsion": BrauerTorsionRecord(
                "double-solid-torsion", 2, 2, True
            ),
            "quartic-double-plane": BrauerTorsionRecord(
                "quartic-double-plane", 2, 1, True
            ),
        }
        self._evaluations = 0

    def list_bundles(self) -> List[Dict]:
        return [asdict(b) for b in self._bundles.values()]

    def evaluate_torsion(self, bundle_id: str, torsion_order: int) -> Dict:
        self._evaluations += 1
        non_rational = torsion_order >= 2
        self._bundles[bundle_id] = BrauerTorsionRecord(
            bundle_id=bundle_id,
            torsion_order=torsion_order,
            h3_z_torsion=1 if non_rational else 0,
            non_rational_unirational=non_rational,
        )
        return {
            "bundle_id": bundle_id,
            "torsion_order": torsion_order,
            "h3_z_torsion": 1 if non_rational else 0,
            "non_rational_unirational": non_rational,
            "status": "BRAUER_TORSION_SEALED" if non_rational else "TORSION_TRIVIAL",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_bundles": len(self._bundles),
            "sealed_bundles": sum(
                1 for b in self._bundles.values() if b.non_rational_unirational
            ),
            "evaluations": self._evaluations,
        }


_instance = ArtinMumfordBrauerTorsionShield()


def get_artin_mumford_shield() -> ArtinMumfordBrauerTorsionShield:
    return _instance
