from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Optional
from app.services.governance.centennial_panopticon import CentennialPanopticonService

router = APIRouter(prefix="/api/governance/centennial-panopticon", tags=["Centennial Panopticon Core"])
service = CentennialPanopticonService()


class HarmonizeSingularityRequest(BaseModel):
    cluster_id: Optional[str] = Field("cluster-ceo-01", description="Target cluster ID to initiate convergence")
    entropy_threshold: Optional[float] = Field(0.0001, description="Entropy reduction threshold ratio")


@router.get("/status")
def get_centennial_status():
    return service.get_status()


@router.get("/subsystems")
def list_centennial_subsystems():
    return service.list_subsystems()


@router.post("/harmonize-singularity")
def harmonize_singularity(req: HarmonizeSingularityRequest):
    return service.harmonize_singularity(
        cluster_id=req.cluster_id or "cluster-ceo-01",
        entropy_threshold=req.entropy_threshold if req.entropy_threshold is not None else 0.0001,
    )
