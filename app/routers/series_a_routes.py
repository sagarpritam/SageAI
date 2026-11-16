"""
FastAPI Router for SageAI Series A Financial & Due Diligence Data Room.
Serves financial unit economics ($840K ARR, 142% NRR), Cap Table, and PDF exports.
"""

import os
from typing import Any, Dict
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from app.services.finance.series_a_data_room import (
    series_a_data_room,
    SERIES_A_PDF_OUTPUT,
    SERIES_A_JSON_OUTPUT,
)

router = APIRouter(
    prefix="/api/finance/series-a",
    tags=["Series A Financial & Due Diligence Data Room"],
)


@router.get("/model")
async def get_series_a_financial_model() -> Dict[str, Any]:
    """Retrieve Series A financial metrics, cohort ARR, and Cap Table."""
    try:
        return series_a_data_room.get_financial_model()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch financial model: {str(e)}")


@router.post("/recompile")
async def recompile_series_a_data_room() -> Dict[str, Any]:
    """Rebuild the Series A Due Diligence PDF and JSON manifest."""
    try:
        manifest = series_a_data_room.compile_data_room()
        return {
            "status": "RECOMPILED",
            "manifest": manifest,
            "message": "Series A Data Room memorandum compiled with cryptographic audit seal.",
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to compile data room: {str(e)}")


@router.get("/pdf")
async def download_series_a_pdf():
    """Download the executive Series A Institutional Investment Memorandum PDF."""
    if not os.path.exists(SERIES_A_PDF_OUTPUT):
        series_a_data_room.compile_data_room()

    if not os.path.exists(SERIES_A_PDF_OUTPUT):
        raise HTTPException(status_code=404, detail="Series A PDF memorandum not found.")

    return FileResponse(
        path=SERIES_A_PDF_OUTPUT,
        media_type="application/pdf",
        filename="SageAI_Series_A_Due_Diligence_Dossier_v8.7.pdf",
    )
