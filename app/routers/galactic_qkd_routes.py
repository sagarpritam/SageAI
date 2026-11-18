from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.security.galactic_qkd_repeater import GalacticQKDRepeaterService

router = APIRouter(prefix="/api/security/galactic-qkd", tags=["Galactic QKD Repeater Constellation"])
service = GalacticQKDRepeaterService()


class DistributeKeysRequest(BaseModel):
    constellation_id: Optional[str] = Field("const-sol-centauri-arc", description="Repeater constellation ID")
    keys_batch_size: Optional[int] = Field(1000000, description="Batch size of quantum keys")


@router.get("/posture")
def get_posture() -> Dict[str, Any]:
    return service.get_posture()


@router.get("/constellations")
def list_constellations() -> List[Dict[str, Any]]:
    return service.list_constellations()


@router.post("/distribute-keys")
def distribute_keys(payload: DistributeKeysRequest) -> Dict[str, Any]:
    return service.distribute_keys(
        constellation_id=payload.constellation_id or "const-sol-centauri-arc",
        keys_batch_size=payload.keys_batch_size if payload.keys_batch_size is not None else 1000000,
    )
