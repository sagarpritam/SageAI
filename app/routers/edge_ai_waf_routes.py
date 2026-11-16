"""
FastAPI Routes for In-Line Edge AI WAF & Zero-Day AST Defense Engine.
"""

from typing import Optional
from fastapi import APIRouter
from pydantic import BaseModel
from app.services.security.edge_ai_waf import edge_ai_waf_engine

router = APIRouter(prefix="/api/security/edge-waf", tags=["Edge AI WAF & AST Defense"])


class FuzzPayloadRequest(BaseModel):
    payload_type: str = "SQLI_POLYGLOT"
    custom_payload: Optional[str] = None


@router.get("/rules")
async def list_waf_rules():
    """List in-line AST edge WAF rules, categories, and block statistics."""
    return edge_ai_waf_engine.list_rules()


@router.get("/metrics")
async def get_waf_metrics():
    """Get total blocked attacks, sub-0.10ms inspection latency, and eBPF offload state."""
    return edge_ai_waf_engine.get_metrics()


@router.post("/fuzz")
async def simulate_fuzz_attack(payload: FuzzPayloadRequest):
    """Simulate zero-day polyglot attack payload and verify line-rate AST parsing."""
    return edge_ai_waf_engine.simulate_fuzz_payload(
        payload_type=payload.payload_type,
        custom_payload=payload.custom_payload
    )
