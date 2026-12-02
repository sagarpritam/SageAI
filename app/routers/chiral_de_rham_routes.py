from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.chiral_de_rham_sheaf_shield import chiral_de_rham_sheaf_shield

router = APIRouter(
    prefix="/api/chiral-de-rham", tags=["Wave 78 - Chiral de Rham Sheaf"]
)


@router.get("/sheaves")
def list_sheaves() -> Dict[str, Any]:
    return chiral_de_rham_sheaf_shield.list_sheaves()


@router.post("/evaluate-chiral-de-rham")
def evaluate_chiral_de_rham(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return chiral_de_rham_sheaf_shield.evaluate_chiral_de_rham(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return chiral_de_rham_sheaf_shield.get_metrics()
