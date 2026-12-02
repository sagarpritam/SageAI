from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.behrend_fantechi_virtual_cycle_barrier import (
    behrend_fantechi_virtual_cycle_barrier,
)

router = APIRouter(
    prefix="/api/behrend-fantechi", tags=["Wave 81 - Behrend-Fantechi Virtual Cycle"]
)


@router.get("/cones")
def list_cones() -> Dict[str, Any]:
    return behrend_fantechi_virtual_cycle_barrier.list_cones()


@router.post("/evaluate-virtual-cycle")
def evaluate_virtual_cycle(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return behrend_fantechi_virtual_cycle_barrier.evaluate_virtual_cycle(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return behrend_fantechi_virtual_cycle_barrier.get_metrics()
