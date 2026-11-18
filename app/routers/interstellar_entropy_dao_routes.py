from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.finance.interstellar_entropy_dao import InterstellarEntropyDAOService

router = APIRouter(prefix="/api/finance/interstellar-entropy-dao", tags=["Interstellar Entropy DAO"])
service = InterstellarEntropyDAOService()


class RetireEntropyRequest(BaseModel):
    vault_id: Optional[str] = Field("vault-orion-cloud-01", description="Thermodynamic sink vault ID")
    entropy_petajoules: Optional[float] = Field(12000.0, description="Entropy offset amount in Petajoules")


@router.get("/summary")
def get_summary() -> Dict[str, Any]:
    return service.get_summary()


@router.get("/vaults")
def list_vaults() -> List[Dict[str, Any]]:
    return service.list_vaults()


@router.post("/retire-offset")
def retire_offset(payload: RetireEntropyRequest) -> Dict[str, Any]:
    return service.retire_entropy_offset(
        vault_id=payload.vault_id or "vault-orion-cloud-01",
        entropy_petajoules=payload.entropy_petajoules if payload.entropy_petajoules is not None else 12000.0,
    )
