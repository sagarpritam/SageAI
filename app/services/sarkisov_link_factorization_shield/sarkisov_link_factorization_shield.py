from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class SarkisovLinkRecord:
    link_id: str
    link_type: str
    degree_drop: int
    factorized: bool


class SarkisovLinkFactorizationShield:
    def __init__(self) -> None:
        self._links: Dict[str, SarkisovLinkRecord] = {
            "sarkisov-type-i": SarkisovLinkRecord("sarkisov-type-i", "Type_I", 2, True),
            "sarkisov-type-ii": SarkisovLinkRecord(
                "sarkisov-type-ii", "Type_II", 3, True
            ),
            "sarkisov-type-iii": SarkisovLinkRecord(
                "sarkisov-type-iii", "Type_III", 1, True
            ),
        }
        self._evaluations = 0

    def list_links(self) -> List[Dict]:
        return [asdict(link) for link in self._links.values()]

    def evaluate_link(self, link_id: str, link_type: str, degree_drop: int) -> Dict:
        self._evaluations += 1
        factorized = (
            link_type in {"Type_I", "Type_II", "Type_III", "Type_IV"}
            and degree_drop >= 0
        )
        self._links[link_id] = SarkisovLinkRecord(
            link_id=link_id,
            link_type=link_type,
            degree_drop=degree_drop,
            factorized=factorized,
        )
        return {
            "link_id": link_id,
            "link_type": link_type,
            "degree_drop": degree_drop,
            "factorized": factorized,
            "status": "SARKISOV_FACTORIZED" if factorized else "INVALID_LINK",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_links": len(self._links),
            "factorized_links": sum(
                1 for link in self._links.values() if link.factorized
            ),
            "evaluations": self._evaluations,
        }


_instance = SarkisovLinkFactorizationShield()


def get_sarkisov_link_shield() -> SarkisovLinkFactorizationShield:
    return _instance
