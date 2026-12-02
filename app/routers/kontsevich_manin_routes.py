from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.kontsevich_manin_gw_shield import kontsevich_manin_gw_shield

router = APIRouter(
    prefix="/api/kontsevich-manin", tags=["Wave 81 - Kontsevich-Manin GW"]
)


@router.get("/axioms")
def list_axioms() -> Dict[str, Any]:
    return kontsevich_manin_gw_shield.list_axioms()


@router.post("/evaluate-km-gw")
def evaluate_km_gw(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return kontsevich_manin_gw_shield.evaluate_km_gw(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return kontsevich_manin_gw_shield.get_metrics()
