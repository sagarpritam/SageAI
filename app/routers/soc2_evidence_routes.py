"""
FastAPI Router for SageAI Enterprise SOC 2 Type II Continuous Evidence Exporter.
Serves compliance telemetry, generates auditor ZIP bundles, and streams downloadable archives.
"""

import os
from typing import Any, Dict
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from app.services.compliance.soc2_evidence_packager import (
    soc2_evidence_packager,
    SOC2_ZIP_OUTPUT,
)

router = APIRouter(
    prefix="/api/compliance/soc2",
    tags=["Enterprise SOC 2 Type II Continuous Evidence"],
)


@router.get("/evidence")
async def get_soc2_evidence() -> Dict[str, Any]:
    """Retrieve current continuous SOC 2 evidence manifest and readiness breakdown."""
    try:
        manifest = soc2_evidence_packager.get_latest_evidence()
        criteria = soc2_evidence_packager.get_trust_services_criteria()
        return {
            "status": "EVIDENCE_COLLECTED",
            "manifest": manifest,
            "trust_services_criteria": criteria,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch SOC 2 evidence: {str(e)}")


@router.post("/generate")
async def generate_soc2_bundle() -> Dict[str, Any]:
    """Rebuild and package the latest continuous SOC 2 Type II evidence ZIP archive."""
    try:
        manifest = soc2_evidence_packager.build_evidence_package()
        return {
            "status": "BUNDLE_GENERATED",
            "manifest": manifest,
            "message": "Continuous SOC 2 Type II audit package successfully compiled and sealed with Merkle audit block.",
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to compile SOC 2 bundle: {str(e)}")


@router.get("/download")
async def download_soc2_zip():
    """Download the auditor-ready continuous SOC 2 Type II evidence ZIP bundle."""
    if not os.path.exists(SOC2_ZIP_OUTPUT):
        soc2_evidence_packager.build_evidence_package()

    if not os.path.exists(SOC2_ZIP_OUTPUT):
        raise HTTPException(status_code=404, detail="SOC 2 Type II evidence bundle not found.")

    return FileResponse(
        path=SOC2_ZIP_OUTPUT,
        media_type="application/zip",
        filename="SageAI_SOC2_Type_II_Audit_Package_v8.7.zip",
    )
