from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class HeliopauseNode:
    node_id: str
    boundary_zone: str
    ena_flux_kev: float
    pickup_gw: float
    active: bool


class PlanetaryHeliopauseInterstellarPickupIonSupergrid:
    def __init__(self) -> None:
        self._nodes: Dict[str, HeliopauseNode] = {
            "heliopause-nose-01": HeliopauseNode(
                "heliopause-nose-01", "heliosheath_nose", 4.2, 4.70, True
            ),
            "heliopause-tail-02": HeliopauseNode(
                "heliopause-tail-02", "heliotail_flank", 3.8, 4.45, True
            ),
            "heliopause-term-03": HeliopauseNode(
                "heliopause-term-03", "termination_shock", 4.0, 4.35, True
            ),
        }
        self._harvest_events = 0
        self._nominal_baseload_gw = 13.500

    def list_nodes(self) -> List[Dict]:
        return [asdict(n) for n in self._nodes.values()]

    def harvest_pickup_power(self, node_id: str, ena_flux_kev: float) -> Dict:
        self._harvest_events += 1
        node = self._nodes.get(node_id)
        boundary_zone = node.boundary_zone if node else "custom_heliopause_zone"
        pickup_gw = round(min(6.5, max(1.5, ena_flux_kev * 1.12)), 3)
        self._nodes[node_id] = HeliopauseNode(
            node_id=node_id,
            boundary_zone=boundary_zone,
            ena_flux_kev=round(ena_flux_kev, 2),
            pickup_gw=pickup_gw,
            active=True,
        )
        return {
            "node_id": node_id,
            "boundary_zone": boundary_zone,
            "ena_flux_kev": round(ena_flux_kev, 2),
            "pickup_gw": pickup_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "status": "PICKUP_ION_HARVESTED",
        }

    def get_metrics(self) -> Dict:
        total_gw = round(sum(n.pickup_gw for n in self._nodes.values() if n.active), 3)
        return {
            "active_nodes": sum(1 for n in self._nodes.values() if n.active),
            "total_pickup_gw": total_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "harvest_events": self._harvest_events,
        }


_instance = PlanetaryHeliopauseInterstellarPickupIonSupergrid()


def get_planetary_heliopause_supergrid() -> (
    PlanetaryHeliopauseInterstellarPickupIonSupergrid
):
    return _instance
