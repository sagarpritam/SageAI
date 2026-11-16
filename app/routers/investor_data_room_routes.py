"""
FastAPI Routes for Institutional Investor LP Data Room & Live Audit Dashboard.
"""

from fastapi import APIRouter
from app.services.finance.investor_data_room import investor_data_room_engine

router = APIRouter(prefix="/api/finance/investor-data-room", tags=["Investor LP Data Room"])


@router.get("/summary")
async def get_investor_data_room_summary():
    """Get Series A Institutional LP Data Room summary, round status, and LP member roster."""
    return investor_data_room_engine.get_room_summary()


@router.get("/certificates")
async def list_audit_certificates():
    """List verifiable audit certificates across DR, Wire Settlement, Red Team, SOC, and STIX."""
    return investor_data_room_engine.get_certificates()


@router.post("/generate-dossier")
async def generate_audit_dossier():
    """Generate and cryptographically seal the comprehensive Institutional LP Audit Dossier."""
    return investor_data_room_engine.generate_audit_dossier()
