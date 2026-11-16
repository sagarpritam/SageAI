"""
FastAPI Routes for Global Anycast Synthetic Traffic Generator & DDoS Stress Testing.
"""

from typing import Optional
from fastapi import APIRouter
from pydantic import BaseModel
from app.services.simulation.synthetic_traffic_generator import synthetic_traffic_generator

router = APIRouter(prefix="/api/simulation/traffic-generator", tags=["Synthetic Traffic Generator"])


class StartStressTestRequest(BaseModel):
    profile_id: str = "SYN_FLOOD_VOLUMETRIC"
    target_rps: Optional[int] = None
    duration_sec: int = 30


class StopStressTestRequest(BaseModel):
    run_id: Optional[str] = None


@router.get("/profiles")
async def list_traffic_profiles():
    """List available synthetic load and volumetric stress testing profiles."""
    return synthetic_traffic_generator.get_profiles()


@router.get("/telemetry")
async def get_traffic_telemetry():
    """Get live multi-POP traffic telemetry, RPS, packet drop rates, and BGP route flaps."""
    return synthetic_traffic_generator.get_telemetry()


@router.post("/start")
async def start_stress_test(payload: StartStressTestRequest):
    """Launch synthetic stress load campaign against Anycast POP infrastructure."""
    return synthetic_traffic_generator.start_stress_test(
        profile_id=payload.profile_id,
        target_rps=payload.target_rps,
        duration_sec=payload.duration_sec,
    )


@router.post("/stop")
async def stop_stress_test(payload: StopStressTestRequest):
    """Stop active synthetic load test and seal run metrics into audit chain."""
    return synthetic_traffic_generator.stop_stress_test(run_id=payload.run_id)
