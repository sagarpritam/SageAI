from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.hein_sun_tangent_cone_shield import hein_sun_tangent_cone_shield

router = APIRouter(prefix="/api/hein-sun", tags=["Wave 89 - Hein-Sun Tangent Cone"])


@router.get("/cones")
def list_cones() -> Dict[str, Any]:
    return hein_sun_tangent_cone_shield.list_cones()


@router.post("/evaluate-tangent-cone")
def evaluate_tangent_cone(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return hein_sun_tangent_cone_shield.evaluate_tangent_cone(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return hein_sun_tangent_cone_shield.get_metrics()
