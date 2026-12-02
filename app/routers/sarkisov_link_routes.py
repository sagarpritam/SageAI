from fastapi import APIRouter
from pydantic import BaseModel

from app.services.sarkisov_link_factorization_shield import get_sarkisov_link_shield

router = APIRouter(prefix="/api/sarkisov-link", tags=["sarkisov-link"])


class EvaluateLinkRequest(BaseModel):
    link_id: str
    link_type: str = "Type_I"
    degree_drop: int = 2


@router.get("/links")
def list_links():
    return {"links": get_sarkisov_link_shield().list_links()}


@router.post("/evaluate-link")
def evaluate_link(req: EvaluateLinkRequest):
    return get_sarkisov_link_shield().evaluate_link(
        req.link_id, req.link_type, req.degree_drop
    )


@router.get("/metrics")
def get_metrics():
    return get_sarkisov_link_shield().get_metrics()
