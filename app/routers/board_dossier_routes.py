"""
FastAPI Router for SageAI Enterprise Board of Directors Security Dossier.
Serves executive security KPIs, $840K ARR SLA reconciliation, and PDF downloads.
"""

import os
from typing import Any, Dict
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from scripts.generate_board_security_dossier import (
    PDF_OUTPUT,
    JSON_OUTPUT,
    build_board_dossier,
)

router = APIRouter(
    prefix="/api/board",
    tags=["Enterprise Board of Directors Security Dossier"],
)


@router.get("/dossier")
async def get_board_dossier() -> Dict[str, Any]:
    """Retrieve structured Board Security Dossier metadata and executive KPIs."""
    if not os.path.exists(JSON_OUTPUT):
        return build_board_dossier()
    try:
        import json
        with open(JSON_OUTPUT, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to read board dossier: {str(e)}")


@router.post("/dossier/generate")
async def regenerate_board_dossier() -> Dict[str, Any]:
    """Recompile the Board of Directors Security Dossier PDF and JSON artifacts."""
    try:
        return build_board_dossier()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate board dossier: {str(e)}")


@router.get("/dossier/pdf")
async def download_board_dossier_pdf():
    """Download the publication-grade Board of Directors Security Dossier PDF."""
    if not os.path.exists(PDF_OUTPUT):
        build_board_dossier()

    if not os.path.exists(PDF_OUTPUT):
        raise HTTPException(status_code=404, detail="Board Dossier PDF not found.")

    return FileResponse(
        path=PDF_OUTPUT,
        media_type="application/pdf",
        filename="SageAI_Board_of_Directors_Security_Dossier_v8.7.pdf",
    )
