from fastapi import APIRouter
from pydantic import BaseModel

from app.services.reid_pagoda_flop_barrier import get_reid_pagoda_barrier

router = APIRouter(prefix="/api/reid-pagoda", tags=["reid-pagoda"])


class EvaluateFlopRequest(BaseModel):
    flop_id: str
    width_k: int = 1
    terminal_index: int = 1


@router.get("/flops")
def list_flops():
    return {"flops": get_reid_pagoda_barrier().list_flops()}


@router.post("/evaluate-flop")
def evaluate_flop(req: EvaluateFlopRequest):
    return get_reid_pagoda_barrier().evaluate_flop(
        req.flop_id, req.width_k, req.terminal_index
    )


@router.get("/metrics")
def get_metrics():
    return get_reid_pagoda_barrier().get_metrics()
