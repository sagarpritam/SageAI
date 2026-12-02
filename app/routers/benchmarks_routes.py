"""Public Security Benchmark & Admin Verification API Routes."""

from typing import List, Optional

from fastapi import APIRouter, Depends, Request
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rate_limit import limiter
from app.core.security import require_role
from app.services.benchmarks.eval_harness import (
    get_latest_benchmark_report,
    run_security_benchmarks,
)

router = APIRouter(prefix="/benchmarks", tags=["Security Benchmarks"])


class RunBenchmarksRequest(BaseModel):
    suites: Optional[List[str]] = None


@router.get("/public")
@limiter.limit("60/minute")
async def get_public_benchmarks(
    request: Request,
    db: AsyncSession = Depends(get_db),
):
    """Public verifiable accuracy, MTTR, and SagePatch compile-pass scorecard."""
    return await get_latest_benchmark_report(db)


@router.post("/run")
@limiter.limit("10/minute")
async def trigger_benchmark_run(
    request: Request,
    payload: Optional[RunBenchmarksRequest] = None,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Execute ground-truth benchmark suites on demand (admin only)."""
    suites = payload.suites if payload else None
    return await run_security_benchmarks(db=db, suites=suites)
