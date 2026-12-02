from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class CosmicRayNode:
    node_id: str
    gcr_channel: str
    rigidity_gv: float
    gcr_gw: float
    active: bool


class PlanetaryInterstellarCosmicRayModulationSupergrid:
    def __init__(self) -> None:
        self._nodes: Dict[str, CosmicRayNode] = {
            "gcr-drift-01": CosmicRayNode(
                "gcr-drift-01", "heliospheric_drift", 12.5, 4.85, True
            ),
            "gcr-forbush-02": CosmicRayNode(
                "gcr-forbush-02", "forbush_decrease", 11.8, 4.60, True
            ),
            "gcr-anomalous-03": CosmicRayNode(
                "gcr-anomalous-03", "anomalous_cr_acr", 11.2, 4.45, True
            ),
        }
        self._harvest_events = 0
        self._nominal_baseload_gw = 13.900

    def list_nodes(self) -> List[Dict]:
        return [asdict(n) for n in self._nodes.values()]

    def harvest_gcr_power(self, node_id: str, rigidity_gv: float) -> Dict:
        self._harvest_events += 1
        node = self._nodes.get(node_id)
        gcr_channel = node.gcr_channel if node else "custom_gcr_channel"
        gcr_gw = round(min(6.9, max(1.5, rigidity_gv * 0.388)), 3)
        self._nodes[node_id] = CosmicRayNode(
            node_id=node_id,
            gcr_channel=gcr_channel,
            rigidity_gv=round(rigidity_gv, 2),
            gcr_gw=gcr_gw,
            active=True,
        )
        return {
            "node_id": node_id,
            "gcr_channel": gcr_channel,
            "rigidity_gv": round(rigidity_gv, 2),
            "gcr_gw": gcr_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "status": "GCR_HARVESTED",
        }

    def get_metrics(self) -> Dict:
        total_gw = round(sum(n.gcr_gw for n in self._nodes.values() if n.active), 3)
        return {
            "active_nodes": sum(1 for n in self._nodes.values() if n.active),
            "total_gcr_gw": total_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "harvest_events": self._harvest_events,
        }


_instance = PlanetaryInterstellarCosmicRayModulationSupergrid()


def get_planetary_cosmic_ray_supergrid() -> (
    PlanetaryInterstellarCosmicRayModulationSupergrid
):
    return _instance
