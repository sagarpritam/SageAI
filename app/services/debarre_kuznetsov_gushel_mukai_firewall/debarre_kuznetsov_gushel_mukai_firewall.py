from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class GmVarietyRecord:
    variety_id: str
    dimension: int
    epw_sextic_dual: bool


class DebarreKuznetsovGushelMukaiFirewall:
    def __init__(self) -> None:
        self._varieties: Dict[str, GmVarietyRecord] = {
            "gm-3fold-epw": GmVarietyRecord("gm-3fold-epw", 3, True),
            "gm-4fold-epw": GmVarietyRecord("gm-4fold-epw", 4, True),
            "gm-5fold-epw": GmVarietyRecord("gm-5fold-epw", 5, True),
        }
        self._evaluations = 0

    def list_varieties(self) -> List[Dict]:
        return [asdict(v) for v in self._varieties.values()]

    def evaluate_gm(self, variety_id: str, dimension: int) -> Dict:
        self._evaluations += 1
        epw_dual = 3 <= dimension <= 6
        self._varieties[variety_id] = GmVarietyRecord(
            variety_id=variety_id,
            dimension=dimension,
            epw_sextic_dual=epw_dual,
        )
        return {
            "variety_id": variety_id,
            "dimension": dimension,
            "epw_sextic_dual": epw_dual,
            "status": "EPW_SEXTIC_SEALED" if epw_dual else "DIMENSION_OUT_OF_RANGE",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_varieties": len(self._varieties),
            "sealed_varieties": sum(
                1 for v in self._varieties.values() if v.epw_sextic_dual
            ),
            "evaluations": self._evaluations,
        }


_instance = DebarreKuznetsovGushelMukaiFirewall()


def get_debarre_gm_firewall() -> DebarreKuznetsovGushelMukaiFirewall:
    return _instance
