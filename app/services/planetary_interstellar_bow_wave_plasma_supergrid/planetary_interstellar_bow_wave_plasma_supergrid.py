from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class BowWaveNode:
    node_id: str
    lism_sector: str
    draping_nt: float
    bowwave_gw: float
    active: bool


class PlanetaryInterstellarBowWavePlasmaSupergrid:
    def __init__(self) -> None:
        self._nodes: Dict[str, BowWaveNode] = {
            "bowwave-lism-apex-01": BowWaveNode(
                "bowwave-lism-apex-01", "lism_apex", 0.45, 4.75, True
            ),
            "bowwave-draping-02": BowWaveNode(
                "bowwave-draping-02", "magnetic_draping", 0.38, 4.50, True
            ),
            "bowwave-wake-03": BowWaveNode(
                "bowwave-wake-03", "interstellar_wake", 0.35, 4.35, True
            ),
        }
        self._harvest_events = 0
        self._nominal_baseload_gw = 13.600

    def list_nodes(self) -> List[Dict]:
        return [asdict(n) for n in self._nodes.values()]

    def harvest_bowwave_power(self, node_id: str, draping_nt: float) -> Dict:
        self._harvest_events += 1
        node = self._nodes.get(node_id)
        lism_sector = node.lism_sector if node else "custom_lism_sector"
        bowwave_gw = round(min(6.6, max(1.5, draping_nt * 10.5)), 3)
        self._nodes[node_id] = BowWaveNode(
            node_id=node_id,
            lism_sector=lism_sector,
            draping_nt=round(draping_nt, 3),
            bowwave_gw=bowwave_gw,
            active=True,
        )
        return {
            "node_id": node_id,
            "lism_sector": lism_sector,
            "draping_nt": round(draping_nt, 3),
            "bowwave_gw": bowwave_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "status": "BOWWAVE_HARVESTED",
        }

    def get_metrics(self) -> Dict:
        total_gw = round(sum(n.bowwave_gw for n in self._nodes.values() if n.active), 3)
        return {
            "active_nodes": sum(1 for n in self._nodes.values() if n.active),
            "total_bowwave_gw": total_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "harvest_events": self._harvest_events,
        }


_instance = PlanetaryInterstellarBowWavePlasmaSupergrid()


def get_planetary_bowwave_supergrid() -> PlanetaryInterstellarBowWavePlasmaSupergrid:
    return _instance
