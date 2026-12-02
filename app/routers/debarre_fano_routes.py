from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.debarre_fano_index_firewall import debarre_fano_index_firewall

router = APIRouter(prefix="/api/debarre-fano", tags=["Wave 84 - Debarre Fano"])


@router.get("/fanos")
def list_fanos() -> Dict[str, Any]:
    return debarre_fano_index_firewall.list_fanos()


@router.post("/evaluate-fano")
def evaluate_fano(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return debarre_fano_index_firewall.evaluate_fano(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return debarre_fano_index_firewall.get_metrics()
