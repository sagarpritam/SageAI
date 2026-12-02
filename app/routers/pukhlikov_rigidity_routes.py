from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.pukhlikov_superrigidity_barrier import pukhlikov_superrigidity_barrier

router = APIRouter(
    prefix="/api/pukhlikov-rigidity", tags=["Wave 85 - Pukhlikov Superrigidity"]
)


@router.get("/hypersurfaces")
def list_hypersurfaces() -> Dict[str, Any]:
    return pukhlikov_superrigidity_barrier.list_hypersurfaces()


@router.post("/evaluate-superrigidity")
def evaluate_superrigidity(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return pukhlikov_superrigidity_barrier.evaluate_superrigidity(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return pukhlikov_superrigidity_barrier.get_metrics()
