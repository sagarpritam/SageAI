from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any, List
from app.services.security.quantum_anomalous_hall import quantum_anomalous_hall_service

router = APIRouter(prefix="/api/security/quantum-anomalous-hall", tags=["Quantum Anomalous Hall"])

class CommutateChannelRequest(BaseModel):
    channel_id: str
    throughput_boost_gbps: float = 250.0

@router.get("/posture")
async def get_posture() -> Dict[str, Any]:
    return quantum_anomalous_hall_service.get_security_posture()

@router.get("/channels")
async def list_channels() -> List[Dict[str, Any]]:
    return quantum_anomalous_hall_service.list_edge_channels()

@router.post("/commutate")
async def commutate_channel(req: CommutateChannelRequest) -> Dict[str, Any]:
    return quantum_anomalous_hall_service.commutate_edge_channel(
        channel_id=req.channel_id,
        throughput_boost_gbps=req.throughput_boost_gbps
    )
