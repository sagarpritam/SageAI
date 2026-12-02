from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class ForeshockNode:
    node_id: str
    wave_mode: str
    frequency_hz: float
    whistler_gw: float
    active: bool


class PlanetaryForeshockWhistlerWaveSupergrid:
    def __init__(self) -> None:
        self._nodes: Dict[str, ForeshockNode] = {
            "foreshock-ulf-01": ForeshockNode(
                "foreshock-ulf-01", "ulf_30s_wave", 0.033, 4.60, True
            ),
            "foreshock-whistler-02": ForeshockNode(
                "foreshock-whistler-02", "1hz_whistler", 1.0, 4.45, True
            ),
            "foreshock-slams-03": ForeshockNode(
                "foreshock-slams-03", "slams_structure", 0.12, 4.25, True
            ),
        }
        self._harvest_events = 0
        self._nominal_baseload_gw = 13.300

    def list_nodes(self) -> List[Dict]:
        return [asdict(n) for n in self._nodes.values()]

    def harvest_whistler_power(self, node_id: str, frequency_hz: float) -> Dict:
        self._harvest_events += 1
        node = self._nodes.get(node_id)
        wave_mode = node.wave_mode if node else "custom_whistler_mode"
        whistler_gw = round(min(6.2, max(1.5, 4.1 + frequency_hz * 0.45)), 3)
        self._nodes[node_id] = ForeshockNode(
            node_id=node_id,
            wave_mode=wave_mode,
            frequency_hz=round(frequency_hz, 3),
            whistler_gw=whistler_gw,
            active=True,
        )
        return {
            "node_id": node_id,
            "wave_mode": wave_mode,
            "frequency_hz": round(frequency_hz, 3),
            "whistler_gw": whistler_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "status": "WHISTLER_HARVESTED",
        }

    def get_metrics(self) -> Dict:
        total_gw = round(
            sum(n.whistler_gw for n in self._nodes.values() if n.active), 3
        )
        return {
            "active_nodes": sum(1 for n in self._nodes.values() if n.active),
            "total_whistler_gw": total_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "harvest_events": self._harvest_events,
        }


_instance = PlanetaryForeshockWhistlerWaveSupergrid()


def get_planetary_foreshock_supergrid() -> PlanetaryForeshockWhistlerWaveSupergrid:
    return _instance
