from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.security.neuromorphic_puf_sentinel import neuromorphic_puf_sentinel

router = APIRouter(prefix="/api/security/neuromorphic-puf", tags=["Neuromorphic PUF Sentinel"])

class ChallengeDeviceRequest(BaseModel):
    device_id: Optional[str] = "puf-dev-us-east-01"

@router.get("/posture")
def get_puf_posture():
    return neuromorphic_puf_sentinel.get_puf_posture()

@router.get("/devices")
def get_devices():
    return neuromorphic_puf_sentinel.get_devices()

@router.post("/challenge-device")
def challenge_device(payload: ChallengeDeviceRequest):
    return neuromorphic_puf_sentinel.challenge_device(
        device_id=payload.device_id or "puf-dev-us-east-01"
    )