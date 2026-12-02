from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class MagnetosheathNode:
    node_id: str
    sector: str
    alfvenic_mach: float
    cascade_gw: float
    active: bool


class PlanetaryMagnetosheathTurbulenceCascadeSupergrid:
    def __init__(self) -> None:
        self._nodes: Dict[str, MagnetosheathNode] = {
            "sheath-subsolar-01": MagnetosheathNode(
                "sheath-subsolar-01", "subsolar_nose", 4.8, 4.55, True
            ),
            "sheath-dawn-flank-02": MagnetosheathNode(
                "sheath-dawn-flank-02", "dawn_flank", 6.1, 4.35, True
            ),
            "sheath-dusk-flank-03": MagnetosheathNode(
                "sheath-dusk-flank-03", "dusk_flank", 5.7, 4.20, True
            ),
        }
        self._harvest_events = 0
        self._nominal_baseload_gw = 13.100

    def list_nodes(self) -> List[Dict]:
        return [asdict(n) for n in self._nodes.values()]

    def harvest_cascade_power(self, node_id: str, alfvenic_mach: float) -> Dict:
        self._harvest_events += 1
        node = self._nodes.get(node_id)
        sector = node.sector if node else "custom_sheath_sector"
        cascade_gw = round(min(6.5, max(1.2, alfvenic_mach * 0.82)), 3)
        self._nodes[node_id] = MagnetosheathNode(
            node_id=node_id,
            sector=sector,
            alfvenic_mach=round(alfvenic_mach, 2),
            cascade_gw=cascade_gw,
            active=True,
        )
        return {
            "node_id": node_id,
            "sector": sector,
            "alfvenic_mach": round(alfvenic_mach, 2),
            "cascade_gw": cascade_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "status": "CASCADE_HARVESTED",
        }

    def get_metrics(self) -> Dict:
        total_gw = round(sum(n.cascade_gw for n in self._nodes.values() if n.active), 3)
        return {
            "active_nodes": sum(1 for n in self._nodes.values() if n.active),
            "total_cascade_gw": total_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "harvest_events": self._harvest_events,
        }


_instance = PlanetaryMagnetosheathTurbulenceCascadeSupergrid()


def get_planetary_magnetosheath_supergrid() -> (
    PlanetaryMagnetosheathTurbulenceCascadeSupergrid
):
    return _instance
