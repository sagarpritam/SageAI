from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class OortLensNode:
    node_id: str
    focal_au: float
    amplification_gain: float
    sgl_gw: float
    active: bool


class PlanetaryInterstellarOortCloudGravitationalLensingSupergrid:
    def __init__(self) -> None:
        self._nodes: Dict[str, OortLensNode] = {
            "sgl-focal-550au-01": OortLensNode(
                "sgl-focal-550au-01", 550.0, 1.0e9, 4.90, True
            ),
            "sgl-focal-650au-02": OortLensNode(
                "sgl-focal-650au-02", 650.0, 1.1e9, 4.65, True
            ),
            "sgl-oort-rim-03": OortLensNode(
                "sgl-oort-rim-03", 800.0, 1.2e9, 4.45, True
            ),
        }
        self._harvest_events = 0
        self._nominal_baseload_gw = 14.000

    def list_nodes(self) -> List[Dict]:
        return [asdict(n) for n in self._nodes.values()]

    def harvest_sgl_power(self, node_id: str, focal_au: float) -> Dict:
        self._harvest_events += 1
        sgl_gw = round(min(7.0, max(1.5, focal_au * 0.0089)), 3)
        self._nodes[node_id] = OortLensNode(
            node_id=node_id,
            focal_au=round(focal_au, 1),
            amplification_gain=1.0e9,
            sgl_gw=sgl_gw,
            active=True,
        )
        return {
            "node_id": node_id,
            "focal_au": round(focal_au, 1),
            "sgl_gw": sgl_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "status": "SGL_HARVESTED",
        }

    def get_metrics(self) -> Dict:
        total_gw = round(sum(n.sgl_gw for n in self._nodes.values() if n.active), 3)
        return {
            "active_nodes": sum(1 for n in self._nodes.values() if n.active),
            "total_sgl_gw": total_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "harvest_events": self._harvest_events,
        }


_instance = PlanetaryInterstellarOortCloudGravitationalLensingSupergrid()


def get_planetary_oort_lens_supergrid() -> (
    PlanetaryInterstellarOortCloudGravitationalLensingSupergrid
):
    return _instance
