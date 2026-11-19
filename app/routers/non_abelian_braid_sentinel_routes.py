from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
from app.services.security.non_abelian_braid_sentinel import non_abelian_braid_service

router = APIRouter(prefix="/api/security/non-abelian-braid-sentinel", tags=["Non-Abelian Braid Sentinel"])

class WeaveBraidRequest(BaseModel):
    cluster_id: str = "NAAS-CLUSTER-KITAEV-NANOWIRE"
    braid_cycles: Optional[int] = 16

@router.get("/posture")
def get_posture() -> Dict[str, Any]:
    return non_abelian_braid_service.get_posture()

@router.get("/clusters")
def get_clusters() -> List[Dict[str, Any]]:
    return non_abelian_braid_service.get_clusters()

@router.post("/weave-braid")
def weave_braid(req: WeaveBraidRequest) -> Dict[str, Any]:
    return non_abelian_braid_service.weave_braid(
        cluster_id=req.cluster_id,
        braid_cycles=req.braid_cycles or 16
    )
