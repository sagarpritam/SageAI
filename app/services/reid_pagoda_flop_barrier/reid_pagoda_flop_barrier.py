from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class PagodaFlopRecord:
    flop_id: str
    width_k: int
    terminal_index: int
    flop_resolved: bool


class ReidPagodaFlopBarrier:
    def __init__(self) -> None:
        self._flops: Dict[str, PagodaFlopRecord] = {
            "pagoda-k1": PagodaFlopRecord("pagoda-k1", 1, 1, True),
            "pagoda-k2": PagodaFlopRecord("pagoda-k2", 2, 1, True),
            "pagoda-k3": PagodaFlopRecord("pagoda-k3", 3, 2, True),
        }
        self._evaluations = 0

    def list_flops(self) -> List[Dict]:
        return [asdict(f) for f in self._flops.values()]

    def evaluate_flop(self, flop_id: str, width_k: int, terminal_index: int) -> Dict:
        self._evaluations += 1
        resolved = width_k >= 1 and terminal_index >= 1
        self._flops[flop_id] = PagodaFlopRecord(
            flop_id=flop_id,
            width_k=width_k,
            terminal_index=terminal_index,
            flop_resolved=resolved,
        )
        return {
            "flop_id": flop_id,
            "width_k": width_k,
            "terminal_index": terminal_index,
            "flop_resolved": resolved,
            "status": "PAGODA_FLOP_RESOLVED" if resolved else "SINGULARITY_BLOCKED",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_flops": len(self._flops),
            "resolved_flops": sum(1 for f in self._flops.values() if f.flop_resolved),
            "evaluations": self._evaluations,
        }


_instance = ReidPagodaFlopBarrier()


def get_reid_pagoda_barrier() -> ReidPagodaFlopBarrier:
    return _instance
