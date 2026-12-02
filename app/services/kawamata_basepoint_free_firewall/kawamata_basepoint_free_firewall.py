from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class BpfDivisorRecord:
    divisor_id: str
    multiple_m: int
    nef_and_big: bool
    semi_ample: bool


class KawamataBasepointFreeFirewall:
    def __init__(self) -> None:
        self._divisors: Dict[str, BpfDivisorRecord] = {
            "bpf-nef-3fold": BpfDivisorRecord("bpf-nef-3fold", 6, True, True),
            "bpf-big-4fold": BpfDivisorRecord("bpf-big-4fold", 12, True, True),
            "bpf-log-5fold": BpfDivisorRecord("bpf-log-5fold", 18, True, True),
        }
        self._evaluations = 0

    def list_divisors(self) -> List[Dict]:
        return [asdict(d) for d in self._divisors.values()]

    def evaluate_bpf(self, divisor_id: str, multiple_m: int, nef_and_big: bool) -> Dict:
        self._evaluations += 1
        semi_ample = nef_and_big and multiple_m >= 1
        self._divisors[divisor_id] = BpfDivisorRecord(
            divisor_id=divisor_id,
            multiple_m=multiple_m,
            nef_and_big=nef_and_big,
            semi_ample=semi_ample,
        )
        return {
            "divisor_id": divisor_id,
            "multiple_m": multiple_m,
            "nef_and_big": nef_and_big,
            "semi_ample": semi_ample,
            "status": "BASEPOINT_FREE" if semi_ample else "BASE_LOCUS_BLOCKED",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_divisors": len(self._divisors),
            "semi_ample_divisors": sum(
                1 for d in self._divisors.values() if d.semi_ample
            ),
            "evaluations": self._evaluations,
        }


_instance = KawamataBasepointFreeFirewall()


def get_kawamata_bpf_firewall() -> KawamataBasepointFreeFirewall:
    return _instance
