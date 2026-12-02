from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.beilinson_drinfeld_chiral_operad_barrier import (
    beilinson_drinfeld_chiral_operad_barrier,
)

router = APIRouter(
    prefix="/api/bd-chiral-operad", tags=["Wave 78 - Beilinson-Drinfeld Chiral Operad"]
)


@router.get("/operads")
def list_operads() -> Dict[str, Any]:
    return beilinson_drinfeld_chiral_operad_barrier.list_operads()


@router.post("/evaluate-bd-operad")
def evaluate_bd_operad(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return beilinson_drinfeld_chiral_operad_barrier.evaluate_bd_operad(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return beilinson_drinfeld_chiral_operad_barrier.get_metrics()
