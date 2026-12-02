from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class HeliotailNode:
    node_id: str
    lobe: str
    lyman_rayleighs: float
    heliotail_gw: float
    active: bool


class PlanetaryInterstellarLymanAlphaHeliotailSupergrid:
    def __init__(self) -> None:
        self._nodes: Dict[str, HeliotailNode] = {
            "heliotail-port-01": HeliotailNode(
                "heliotail-port-01", "port_lobe", 850.0, 4.75, True
            ),
            "heliotail-starboard-02": HeliotailNode(
                "heliotail-starboard-02", "starboard_lobe", 820.0, 4.55, True
            ),
            "heliotail-core-03": HeliotailNode(
                "heliotail-core-03", "central_axis", 790.0, 4.40, True
            ),
        }
        self._harvest_events = 0
        self._nominal_baseload_gw = 13.700

    def list_nodes(self) -> List[Dict]:
        return [asdict(n) for n in self._nodes.values()]

    def harvest_heliotail_power(self, node_id: str, lyman_rayleighs: float) -> Dict:
        self._harvest_events += 1
        node = self._nodes.get(node_id)
        lobe = node.lobe if node else "custom_heliotail_lobe"
        heliotail_gw = round(min(6.7, max(1.5, lyman_rayleighs * 0.0056)), 3)
        self._nodes[node_id] = HeliotailNode(
            node_id=node_id,
            lobe=lobe,
            lyman_rayleighs=round(lyman_rayleighs, 1),
            heliotail_gw=heliotail_gw,
            active=True,
        )
        return {
            "node_id": node_id,
            "lobe": lobe,
            "lyman_rayleighs": round(lyman_rayleighs, 1),
            "heliotail_gw": heliotail_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "status": "HELIOTAIL_HARVESTED",
        }

    def get_metrics(self) -> Dict:
        total_gw = round(
            sum(n.heliotail_gw for n in self._nodes.values() if n.active), 3
        )
        return {
            "active_nodes": sum(1 for n in self._nodes.values() if n.active),
            "total_heliotail_gw": total_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "harvest_events": self._harvest_events,
        }


_instance = PlanetaryInterstellarLymanAlphaHeliotailSupergrid()


def get_planetary_heliotail_supergrid() -> (
    PlanetaryInterstellarLymanAlphaHeliotailSupergrid
):
    return _instance
