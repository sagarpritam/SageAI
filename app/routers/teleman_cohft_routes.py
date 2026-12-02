from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.teleman_cohft_reconstruction_barrier import (
    teleman_cohft_reconstruction_barrier,
)

router = APIRouter(prefix="/api/teleman-cohft", tags=["Wave 79 - Teleman CohFT"])


@router.get("/cohfts")
def list_cohfts() -> Dict[str, Any]:
    return teleman_cohft_reconstruction_barrier.list_cohfts()


@router.post("/evaluate-cohft")
def evaluate_cohft(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return teleman_cohft_reconstruction_barrier.evaluate_cohft(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return teleman_cohft_reconstruction_barrier.get_metrics()
