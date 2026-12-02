from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class MmpRunRecord:
    run_id: str
    pair_type: str
    flips_count: int
    canonical_ring_fg: bool
    terminated: bool


class BchmMinimalModelFirewall:
    def __init__(self) -> None:
        self._runs: Dict[str, MmpRunRecord] = {
            "bchm-klt-3fold": MmpRunRecord(
                "bchm-klt-3fold", "klt_general_type", 5, True, True
            ),
            "bchm-klt-4fold": MmpRunRecord(
                "bchm-klt-4fold", "klt_mori_fiber", 9, True, True
            ),
            "bchm-dlt-4fold": MmpRunRecord(
                "bchm-dlt-4fold", "dlt_log_canonical", 11, True, True
            ),
        }
        self._evaluations = 0

    def list_runs(self) -> List[Dict]:
        return [asdict(r) for r in self._runs.values()]

    def evaluate_mmp(self, run_id: str, pair_type: str, flips_count: int) -> Dict:
        self._evaluations += 1
        terminated = flips_count >= 0 and flips_count <= 64
        canonical_ring_fg = terminated and ("klt" in pair_type or "dlt" in pair_type)
        self._runs[run_id] = MmpRunRecord(
            run_id=run_id,
            pair_type=pair_type,
            flips_count=flips_count,
            canonical_ring_fg=canonical_ring_fg,
            terminated=terminated,
        )
        return {
            "run_id": run_id,
            "pair_type": pair_type,
            "flips_count": flips_count,
            "canonical_ring_fg": canonical_ring_fg,
            "terminated": terminated,
            "status": "MMP_TERMINATED" if terminated else "FLIP_CYCLE_BLOCKED",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_runs": len(self._runs),
            "terminated_runs": sum(1 for r in self._runs.values() if r.terminated),
            "evaluations": self._evaluations,
        }


_instance = BchmMinimalModelFirewall()


def get_bchm_mmp_firewall() -> BchmMinimalModelFirewall:
    return _instance
