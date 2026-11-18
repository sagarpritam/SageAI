from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.infrastructure.hypersonic_waverider_logistics import HypersonicWaveriderService

router = APIRouter(prefix="/api/infrastructure/hypersonic-waverider", tags=["Hypersonic WaveRider Logistics"])
service = HypersonicWaveriderService()


class FlightDispatchRequest(BaseModel):
    corridor_id: Optional[str] = Field("waverider-corridor-tokyo-frankfurt-01", description="Corridor ID")
    payload_tons: Optional[float] = Field(15.0, description="Payload weight in metric tons")


@router.get("/telemetry")
def get_telemetry() -> Dict[str, Any]:
    return service.get_telemetry()


@router.get("/corridors")
def list_corridors() -> List[Dict[str, Any]]:
    return service.list_corridors()


@router.post("/dispatch-flight")
def dispatch_flight(payload: FlightDispatchRequest) -> Dict[str, Any]:
    return service.dispatch_flight(
        corridor_id=payload.corridor_id or "waverider-corridor-tokyo-frankfurt-01",
        payload_tons=payload.payload_tons if payload.payload_tons is not None else 15.0,
    )
