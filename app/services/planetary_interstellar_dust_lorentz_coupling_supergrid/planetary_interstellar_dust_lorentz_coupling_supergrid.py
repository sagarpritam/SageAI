from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class DustLorentzNode:
    node_id: str
    grain_regime: str
    charge_to_mass: float
    lorentz_gw: float
    active: bool


class PlanetaryInterstellarDustLorentzCouplingSupergrid:
    def __init__(self) -> None:
        self._nodes: Dict[str, DustLorentzNode] = {
            "dust-lorentz-01": DustLorentzNode(
                "dust-lorentz-01", "submicron_silicate", 1.85, 4.80, True
            ),
            "dust-lorentz-02": DustLorentzNode(
                "dust-lorentz-02", "carbonaceous_pah", 1.72, 4.60, True
            ),
            "dust-lorentz-03": DustLorentzNode(
                "dust-lorentz-03", "iron_oxide_core", 1.60, 4.40, True
            ),
        }
        self._harvest_events = 0
        self._nominal_baseload_gw = 13.800

    def list_nodes(self) -> List[Dict]:
        return [asdict(n) for n in self._nodes.values()]

    def harvest_lorentz_power(self, node_id: str, charge_to_mass: float) -> Dict:
        self._harvest_events += 1
        node = self._nodes.get(node_id)
        grain_regime = node.grain_regime if node else "custom_dust_regime"
        lorentz_gw = round(min(6.8, max(1.5, charge_to_mass * 2.55)), 3)
        self._nodes[node_id] = DustLorentzNode(
            node_id=node_id,
            grain_regime=grain_regime,
            charge_to_mass=round(charge_to_mass, 2),
            lorentz_gw=lorentz_gw,
            active=True,
        )
        return {
            "node_id": node_id,
            "grain_regime": grain_regime,
            "charge_to_mass": round(charge_to_mass, 2),
            "lorentz_gw": lorentz_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "status": "LORENTZ_DUST_HARVESTED",
        }

    def get_metrics(self) -> Dict:
        total_gw = round(sum(n.lorentz_gw for n in self._nodes.values() if n.active), 3)
        return {
            "active_nodes": sum(1 for n in self._nodes.values() if n.active),
            "total_lorentz_gw": total_gw,
            "nominal_baseload_gw": self._nominal_baseload_gw,
            "harvest_events": self._harvest_events,
        }


_instance = PlanetaryInterstellarDustLorentzCouplingSupergrid()


def get_planetary_dust_lorentz_supergrid() -> (
    PlanetaryInterstellarDustLorentzCouplingSupergrid
):
    return _instance
