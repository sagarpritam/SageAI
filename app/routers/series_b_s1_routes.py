"""FastAPI Router for Series B Growth Engine, SEC Form S-1 Draft Generator & FX Treasury Portal."""

from typing import Any, Dict, Optional
from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.services.finance.series_b_s1_treasury import series_b_s1_service

router = APIRouter(prefix="/api/finance/series-b-s1", tags=["Series B Growth & SEC S-1 Treasury"])


class GenerateProspectusRequest(BaseModel):
    filing_entity: Optional[str] = Field("SageAI, Inc.", description="Corporate entity name for SEC S-1 filing")


@router.get("/overview", response_model=Dict[str, Any])
async def get_overview():
    """Returns Series B expansion metrics, $14.8M ARR, 142% NRR, and $120M valuation trajectory."""
    return series_b_s1_service.get_overview()


@router.get("/treasury", response_model=Dict[str, Any])
async def get_treasury():
    """Returns multi-currency treasury reserves across USD, EUR, GBP, JPY and active FX hedge postures."""
    return series_b_s1_service.get_treasury()


@router.post("/generate-prospectus")
async def generate_prospectus(req: GenerateProspectusRequest):
    """Auto-compiles SEC Regulation S-K Form S-1 Registration Statement with EDGAR seal."""
    receipt = series_b_s1_service.generate_s1_prospectus(filing_entity=req.filing_entity or "SageAI, Inc.")
    return {"status": "SUCCESS", "receipt": receipt}
