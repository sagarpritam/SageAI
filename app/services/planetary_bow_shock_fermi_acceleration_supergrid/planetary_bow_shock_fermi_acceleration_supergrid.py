from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class BowShockNode:
    node_id: str
    regime: str
    compression_ratio: float
    fermi_gw: float
    active: bool


class PlanetaryBowShockFermiAccelerationSupergrid:
    def __init__(self) -> None:
        self._nodes: Dict[str, BowShockNode] = {
            "bowshock-quasi-par-01": BowShockNode(
                "bowshock-quasi-par-01", "quasi_parallel", 3.8, 4.55, True
            ),
            "bowshock-quasi-perp-02": BowShockNode(
                "bowshock-quasi-perp-02", "quasi_perpendicular", 3.6, 4.40, True
            ),
            "bowshock-foreshock-03": BowShockNode(
                "bowshock-foreshock-03", "foreshock_ion_beam", 3.5, 4.25, True
            ),
        }
        self._harvest_events = 0
        self._nominal_baseload_gw = 13.200

    def list_nodes(self) -> List[Dict]:
        return [asdict(n) for n in self._nodes.values()]

    def harvest_fermi_power(self, node_id: str, compression_ratio: float) -> Dict:
        self._harvest_events += 1
        node = self._nodes.get(node_id)
        regime = node.regime if node else "custom_bowshock_regime"
        fermi_gw = round(min(6.0, max(1.5, compression_ratio * 1.18)), 3)
        self._nodes[node_id] = BowShockNode(
            node_id=node_id,
            regime=regime,
            compression_ratio=round(compression_ratio, 2),
            fermi_gw=fermi_gw,
            active=True,
        )
        return {
            "node_id": node_id,
            "regime": regime,
            "compression_ratio": round(compression_ratio, 2),
            "fermi_gw": fermi_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "status": "FERMI_HARVESTED",
        }

    def get_metrics(self) -> Dict:
        total_gw = round(sum(n.fermi_gw for n in self._nodes.values() if n.active), 3)
        return {
            "active_nodes": sum(1 for n in self._nodes.values() if n.active),
            "total_fermi_gw": total_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "harvest_events": self._harvest_events,
        }


_instance = PlanetaryBowShockFermiAccelerationSupergrid()


def get_planetary_bowshock_supergrid() -> PlanetaryBowShockFermiAccelerationSupergrid:
    return _instance
