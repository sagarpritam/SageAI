from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.abbasi_fano_birational_firewall import abbasi_fano_birational_firewall

router = APIRouter(
    prefix="/api/abbasi-fano", tags=["Wave 89 - Abbasi Fano K-Stability"]
)


@router.get("/strata")
def list_strata() -> Dict[str, Any]:
    return abbasi_fano_birational_firewall.list_strata()


@router.post("/evaluate-stratum")
def evaluate_stratum(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return abbasi_fano_birational_firewall.evaluate_stratum(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return abbasi_fano_birational_firewall.get_metrics()
