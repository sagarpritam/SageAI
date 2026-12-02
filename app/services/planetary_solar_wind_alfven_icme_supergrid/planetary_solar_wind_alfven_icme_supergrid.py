from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class IcmeNode:
    node_id: str
    flux_rope_type: str
    bz_nt: float
    icme_gw: float
    active: bool


class PlanetarySolarWindAlfvenIcmeSupergrid:
    def __init__(self) -> None:
        self._nodes: Dict[str, IcmeNode] = {
            "icme-sheath-01": IcmeNode(
                "icme-sheath-01", "magnetic_cloud_rope", -18.5, 4.65, True
            ),
            "icme-alfven-02": IcmeNode(
                "icme-alfven-02", "alfvenic_wind_stream", -12.0, 4.45, True
            ),
            "icme-shock-03": IcmeNode(
                "icme-shock-03", "ip_shock_sheath", -15.2, 4.30, True
            ),
        }
        self._harvest_events = 0
        self._nominal_baseload_gw = 13.400

    def list_nodes(self) -> List[Dict]:
        return [asdict(n) for n in self._nodes.values()]

    def harvest_icme_power(self, node_id: str, bz_nt: float) -> Dict:
        self._harvest_events += 1
        node = self._nodes.get(node_id)
        flux_rope_type = node.flux_rope_type if node else "custom_icme_rope"
        icme_gw = round(min(6.4, max(1.5, abs(bz_nt) * 0.25)), 3)
        self._nodes[node_id] = IcmeNode(
            node_id=node_id,
            flux_rope_type=flux_rope_type,
            bz_nt=round(bz_nt, 2),
            icme_gw=icme_gw,
            active=True,
        )
        return {
            "node_id": node_id,
            "flux_rope_type": flux_rope_type,
            "bz_nt": round(bz_nt, 2),
            "icme_gw": icme_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "status": "ICME_HARVESTED",
        }

    def get_metrics(self) -> Dict:
        total_gw = round(sum(n.icme_gw for n in self._nodes.values() if n.active), 3)
        return {
            "active_nodes": sum(1 for n in self._nodes.values() if n.active),
            "total_icme_gw": total_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "harvest_events": self._harvest_events,
        }


_instance = PlanetarySolarWindAlfvenIcmeSupergrid()


def get_planetary_icme_supergrid() -> PlanetarySolarWindAlfvenIcmeSupergrid:
    return _instance
