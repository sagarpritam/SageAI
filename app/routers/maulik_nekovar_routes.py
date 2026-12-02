from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.maulik_nekovar_dt_pt_firewall import maulik_nekovar_dt_pt_firewall

router = APIRouter(
    prefix="/api/maulik-nekovar", tags=["Wave 80 - Maulik-Nekovar DT/PT"]
)


@router.get("/vertices")
def list_vertices() -> Dict[str, Any]:
    return maulik_nekovar_dt_pt_firewall.list_vertices()


@router.post("/evaluate-dt-pt")
def evaluate_dt_pt(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return maulik_nekovar_dt_pt_firewall.evaluate_dt_pt(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return maulik_nekovar_dt_pt_firewall.get_metrics()
