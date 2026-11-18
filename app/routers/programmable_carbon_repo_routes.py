from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.finance.programmable_carbon_repo_facility import ProgrammableCarbonRepoService

router = APIRouter(prefix="/api/finance/programmable-carbon-repo", tags=["Programmable Carbon Repo"])
service = ProgrammableCarbonRepoService()


class ExecuteRepoRequest(BaseModel):
    facility_id: str = Field(..., description="Target repo facility identifier")
    repo_amount_usd: Optional[float] = Field(
        75000000.0, description="Gross repo liquidity financing in USD"
    )


@router.get("/summary")
def get_carbon_repo_summary() -> Dict[str, Any]:
    try:
        return service.get_summary()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/facilities")
def list_repo_facilities() -> List[Dict[str, Any]]:
    try:
        return service.list_facilities()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/execute-repo")
def execute_carbon_repo_transaction(req: ExecuteRepoRequest) -> Dict[str, Any]:
    try:
        return service.execute_repo(
            facility_id=req.facility_id,
            repo_amount_usd=req.repo_amount_usd or 75000000.0,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
