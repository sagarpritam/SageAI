"""
FastAPI Routes for Global Edge RPKI ROA BGP Route Hijack Guard.
"""

from fastapi import APIRouter
from pydantic import BaseModel
from app.services.infrastructure.rpki_roa_guard import rpki_roa_guard_engine

router = APIRouter(prefix="/api/infrastructure/rpki-roa", tags=["RPKI ROA BGP Hijack Guard"])


class BlackholeRequest(BaseModel):
    announcement_id: str = "ROA-ANN-ROGUE-01"


@router.get("/announcements")
async def list_announcements():
    """List Anycast BGP prefix announcements and their RPKI ROA validation states."""
    return rpki_roa_guard_engine.list_announcements()


@router.get("/metrics")
async def get_metrics():
    """Get RPKI RTR cache status, active blackhole filters, and BGP spoof drop rate."""
    return rpki_roa_guard_engine.get_metrics()


@router.post("/blackhole")
async def blackhole_hijack(payload: BlackholeRequest):
    """Preemptively blackhole a rogue BGP route announcement via eBPF XDP and community 65535:666."""
    return rpki_roa_guard_engine.blackhole_hijack(announcement_id=payload.announcement_id)
