from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
from app.services.security.chiral_anomaly_wzw_sentinel import chiral_anomaly_wzw_service

router = APIRouter(prefix="/api/security/chiral-anomaly-wzw", tags=["Chiral Anomaly WZW Sentinel"])

class EvaluateCocycleRequest(BaseModel):
    manifold_id: str = "CAWS-MANIFOLD-SU3-CHIRAL"
    differential_order: Optional[int] = 5

@router.get("/posture")
def get_posture() -> Dict[str, Any]:
    return chiral_anomaly_wzw_service.get_posture()

@router.get("/manifolds")
def get_manifolds() -> List[Dict[str, Any]]:
    return chiral_anomaly_wzw_service.get_manifolds()

@router.post("/evaluate-cocycle")
def evaluate_cocycle(req: EvaluateCocycleRequest) -> Dict[str, Any]:
    return chiral_anomaly_wzw_service.evaluate_cocycle(
        manifold_id=req.manifold_id,
        differential_order=req.differential_order or 5
    )
