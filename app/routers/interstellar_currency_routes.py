from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.finance.interstellar_currency_mint import InterstellarCurrencyMintService

router = APIRouter(prefix="/api/finance/interstellar-currency", tags=["Interstellar Reserve Currency Mint"])
service = InterstellarCurrencyMintService()


class MintCurrencyRequest(BaseModel):
    vault_id: Optional[str] = Field("isrc-vault-sol-01", description="Energy reserve depository vault ID")
    amount_isrc: Optional[float] = Field(5000000.0, description="Amount of ISRC tokens to mint")


@router.get("/summary")
def get_summary() -> Dict[str, Any]:
    return service.get_summary()


@router.get("/reserves")
def list_reserves() -> List[Dict[str, Any]]:
    return service.list_reserves()


@router.post("/mint-currency")
def mint_currency(payload: MintCurrencyRequest) -> Dict[str, Any]:
    return service.mint_currency(
        vault_id=payload.vault_id or "isrc-vault-sol-01",
        amount_isrc=payload.amount_isrc if payload.amount_isrc is not None else 5000000.0,
    )
