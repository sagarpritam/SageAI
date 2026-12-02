from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass
class JacobianRecord:
    jacobian_id: str
    h21_dimension: int
    theta_singularity_dim: int
    non_rational_cubic: bool


class ClemensGriffithsIntermediateJacobianFirewall:
    def __init__(self) -> None:
        self._jacobians: Dict[str, JacobianRecord] = {
            "cubic-3fold-j3": JacobianRecord("cubic-3fold-j3", 5, 0, True),
            "cubic-3fold-fano": JacobianRecord("cubic-3fold-fano", 5, 0, True),
            "prym-jacobian-5": JacobianRecord("prym-jacobian-5", 5, 0, True),
        }
        self._evaluations = 0

    def list_jacobians(self) -> List[Dict]:
        return [asdict(j) for j in self._jacobians.values()]

    def evaluate_jacobian(self, jacobian_id: str, h21_dimension: int) -> Dict:
        self._evaluations += 1
        non_rational = h21_dimension == 5
        self._jacobians[jacobian_id] = JacobianRecord(
            jacobian_id=jacobian_id,
            h21_dimension=h21_dimension,
            theta_singularity_dim=0,
            non_rational_cubic=non_rational,
        )
        return {
            "jacobian_id": jacobian_id,
            "h21_dimension": h21_dimension,
            "theta_singularity_dim": 0,
            "non_rational_cubic": non_rational,
            "status": "INTERMEDIATE_JACOBIAN_SEALED"
            if non_rational
            else "JACOBIAN_MISMATCH",
        }

    def get_metrics(self) -> Dict:
        return {
            "total_jacobians": len(self._jacobians),
            "sealed_jacobians": sum(
                1 for j in self._jacobians.values() if j.non_rational_cubic
            ),
            "evaluations": self._evaluations,
        }


_instance = ClemensGriffithsIntermediateJacobianFirewall()


def get_clemens_griffiths_firewall() -> ClemensGriffithsIntermediateJacobianFirewall:
    return _instance
