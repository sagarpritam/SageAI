"""
FastAPI Router for SageAI Series A Closing Wire & Stock Ledger Settlement Engine.
Exposes wire receipt status, Fedwire clearance processing, and cryptographic cap table ledger locking.
"""

from typing import Any, Dict, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.finance.series_a_settlement_engine import series_a_settlement_engine

router = APIRouter(
    prefix="/api/finance/settlement",
    tags=["Series A Closing Wire & Stock Ledger Settlement"],
)


class ProcessWiresRequest(BaseModel):
    investor_id: Optional[str] = Field(
        None,
        description="Optional investor ID to settle specifically (e.g. INV-APEX-01) or None for all",
    )


class LockLedgerRequest(BaseModel):
    signatory_cfo: Optional[str] = Field(
        None,
        description="Name and title of authorized signatory CFO",
    )


@router.get("/status")
async def get_settlement_status() -> Dict[str, Any]:
    """Retrieve Series A round wire receipt status, investor allocations, and cap table ledger state."""
    try:
        return series_a_settlement_engine.get_settlement_status()
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to fetch settlement status: {str(e)}"
        )


@router.post("/process-wires")
async def process_wires(payload: Optional[ProcessWiresRequest] = None) -> Dict[str, Any]:
    """Process incoming institutional Fedwires and verify clearance across custody banks."""
    try:
        investor_id = payload.investor_id if payload else None
        return series_a_settlement_engine.process_wires(investor_id=investor_id)
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to process wires: {str(e)}"
        )


@router.post("/lock-ledger")
async def lock_cap_table_ledger(
    payload: Optional[LockLedgerRequest] = None,
) -> Dict[str, Any]:
    """Tokenize Series A stock certificates, lock cap table ledger, and seal Merkle audit proof."""
    try:
        signatory = payload.signatory_cfo if payload else None
        return series_a_settlement_engine.lock_cap_table_ledger(signatory_cfo=signatory)
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to lock cap table ledger: {str(e)}"
        )
