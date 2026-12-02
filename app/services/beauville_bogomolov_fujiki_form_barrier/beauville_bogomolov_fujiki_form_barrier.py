from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class BbfFormRecord:
    form_id: str
    fujiki_constant: int
    signature_pos: int
    bbf_nondegenerate: bool


class BeauvilleBogomolovFujikiFormBarrier:
    def __init__(self) -> None:
        self._forms: Dict[str, BbfFormRecord] = {
            "bbf-k3n-2": BbfFormRecord("bbf-k3n-2", 3, 3, True),
            "bbf-og10": BbfFormRecord("bbf-og10", 945, 3, True),
            "bbf-kum2": BbfFormRecord("bbf-kum2", 9, 3, True),
        }
        self._evaluations = 0

    def list_forms(self) -> List[Dict]:
        return [asdict(f) for f in self._forms.values()]

    def evaluate_bbf(self, form_id: str, fujiki_constant: int) -> Dict:
        self._evaluations += 1
        nondeg = fujiki_constant > 0
        self._forms[form_id] = BbfFormRecord(
            form_id=form_id,
            fujiki_constant=fujiki_constant,
            signature_pos=3,
            bbf_nondegenerate=nondeg,
        )
        return {
            "form_id": form_id,
            "fujiki_constant": fujiki_constant,
            "signature_pos": 3,
            "bbf_nondegenerate": nondeg,
            "status": "BBF_FORM_VERIFIED" if nondeg else "DEGENERATE_FORM",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_forms": len(self._forms),
            "nondegenerate_forms": sum(
                1 for f in self._forms.values() if f.bbf_nondegenerate
            ),
            "evaluations": self._evaluations,
        }


_instance = BeauvilleBogomolovFujikiFormBarrier()


def get_bbf_form_barrier() -> BeauvilleBogomolovFujikiFormBarrier:
    return _instance
