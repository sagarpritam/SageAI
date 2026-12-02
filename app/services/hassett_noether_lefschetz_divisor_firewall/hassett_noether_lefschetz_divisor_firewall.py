from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class NlDivisorRecord:
    divisor_id: str
    discriminant_d: int
    admissible: bool


class HassettNoetherLefschetzDivisorFirewall:
    def __init__(self) -> None:
        self._divisors: Dict[str, NlDivisorRecord] = {
            "hassett-C14": NlDivisorRecord("hassett-C14", 14, True),
            "hassett-C26": NlDivisorRecord("hassett-C26", 26, True),
            "hassett-C42": NlDivisorRecord("hassett-C42", 42, True),
        }
        self._evaluations = 0

    def list_divisors(self) -> List[Dict]:
        return [asdict(d) for d in self._divisors.values()]

    def evaluate_divisor(self, divisor_id: str, discriminant_d: int) -> Dict:
        self._evaluations += 1
        admissible = discriminant_d > 6 and (discriminant_d % 6 in (0, 2))
        self._divisors[divisor_id] = NlDivisorRecord(
            divisor_id=divisor_id,
            discriminant_d=discriminant_d,
            admissible=admissible,
        )
        return {
            "divisor_id": divisor_id,
            "discriminant_d": discriminant_d,
            "admissible": admissible,
            "status": "HASSETT_DIVISOR_ADMISSIBLE" if admissible else "NON_ADMISSIBLE",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_divisors": len(self._divisors),
            "admissible_divisors": sum(
                1 for d in self._divisors.values() if d.admissible
            ),
            "evaluations": self._evaluations,
        }


_instance = HassettNoetherLefschetzDivisorFirewall()


def get_hassett_nl_firewall() -> HassettNoetherLefschetzDivisorFirewall:
    return _instance
