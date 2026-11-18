from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.security.atmospheric_lidar_mesh import AtmosphericLidarMeshService

router = APIRouter(prefix="/api/security/atmospheric-lidar", tags=["Atmospheric Lidar"])
service = AtmosphericLidarMeshService()


class CompensateBeamRequest(BaseModel):
    station_id: str = Field(..., description="Target atmospheric lidar station ID")
    deformable_actuators: Optional[int] = Field(
        4096, description="Number of active deformable mirror actuators"
    )


@router.get("/posture")
def get_lidar_posture() -> Dict[str, Any]:
    try:
        return service.get_posture()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/stations")
def list_lidar_stations() -> List[Dict[str, Any]]:
    try:
        return service.list_stations()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/compensate-beam")
def compensate_atmospheric_beam(req: CompensateBeamRequest) -> Dict[str, Any]:
    try:
        return service.compensate_beam(
            station_id=req.station_id,
            deformable_actuators=req.deformable_actuators or 4096,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
