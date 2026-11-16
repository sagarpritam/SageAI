"""
FastAPI Router for SageAI Series A Institutional Term Sheet Simulator & Syndicate Closing Engine.
Exposes term sheet economics, investor syndicate allocations, and legal counter-signature execution.
"""

from typing import Any, Dict
from fastapi import APIRouter, HTTPException

from app.services.finance.series_a_term_sheet_simulator import series_a_term_sheet_simulator

router = APIRouter(
    prefix="/api/finance/term-sheet",
    tags=["Series A Term Sheet & Syndicate Closing"],
)


@router.get("/model")
async def get_term_sheet_model() -> Dict[str, Any]:
    """Retrieve Series A term sheet model, NVCA legal terms, and syndicate allocations."""
    try:
        return series_a_term_sheet_simulator.get_term_sheet_model()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch term sheet model: {str(e)}")


@router.post("/execute")
async def execute_term_sheet() -> Dict[str, Any]:
    """Execute counter-signature, seal closing package in Merkle audit ledger, and write JSON receipt."""
    try:
        return series_a_term_sheet_simulator.execute_term_sheet()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to execute term sheet: {str(e)}")
