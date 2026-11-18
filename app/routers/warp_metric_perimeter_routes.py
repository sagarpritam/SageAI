from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.security.warp_metric_perimeter import WarpMetricPerimeterService

router = APIRouter(prefix="/api/security/warp-metric-perimeter", tags=["Warp Metric Perimeter Guard"])
service = WarpMetricPerimeterService()


class DistortionScanRequest(BaseModel):
    sensor_id: Optional[str] = Field("sensor-lagrange-l1-01", description="Graviton interferometer sensor ID")
    target_radius_km: Optional[float] = Field(750000.0, description="Target perimeter radius in km")


@router.get("/posture")
def get_posture() -> Dict[str, Any]:
    return service.get_posture()


@router.get("/sensors")
def list_sensors() -> List[Dict[str, Any]]:
    return service.list_sensors()


@router.post("/scan-distortion")
def scan_distortion(payload: DistortionScanRequest) -> Dict[str, Any]:
    return service.scan_distortion(
        sensor_id=payload.sensor_id or "sensor-lagrange-l1-01",
        target_radius_km=payload.target_radius_km if payload.target_radius_km is not None else 750000.0,
    )
