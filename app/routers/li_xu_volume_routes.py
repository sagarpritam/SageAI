from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.li_xu_normalized_volume_firewall import (
    li_xu_normalized_volume_firewall,
)

router = APIRouter(
    prefix="/api/li-xu-volume", tags=["Wave 88 - Li-Xu Normalized Volume"]
)


@router.get("/cones")
def list_cones() -> Dict[str, Any]:
    return li_xu_normalized_volume_firewall.list_cones()


@router.post("/evaluate-volume")
def evaluate_volume(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return li_xu_normalized_volume_firewall.evaluate_volume(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return li_xu_normalized_volume_firewall.get_metrics()
