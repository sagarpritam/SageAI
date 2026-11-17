from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.finance.cat_bond_syndicate import cat_bond_syndicate

router = APIRouter(prefix="/api/finance/cat-bond-syndicate", tags=["Cat Bond Syndicate"])

class TriggerParametricRequest(BaseModel):
    bond_id: Optional[str] = "cat-bond-subsea-cut"

@router.get("/summary")
def get_syndicate_summary():
    return cat_bond_syndicate.get_syndicate_summary()

@router.get("/bonds")
def get_bonds():
    return cat_bond_syndicate.get_bonds()

@router.post("/trigger-parametric")
def trigger_parametric(payload: TriggerParametricRequest):
    return cat_bond_syndicate.trigger_parametric_evaluation(
        bond_id=payload.bond_id or "cat-bond-subsea-cut"
    )