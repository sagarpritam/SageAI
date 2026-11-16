"""
FastAPI Routes for Automated LP Quarterly Investor Report Generator.
"""

from fastapi import APIRouter
from pydantic import BaseModel
from app.services.finance.quarterly_investor_report import quarterly_investor_report

router = APIRouter(prefix="/api/finance/quarterly-report", tags=["Quarterly Investor Report"])


class GenerateReportRequest(BaseModel):
    quarter: str = "Q4"
    fiscal_year: int = 2026


@router.get("/metrics")
async def get_financial_kpi_metrics():
    """Retrieve verified financial and operational metrics (ARR, NDR, gross margin, runway)."""
    return quarterly_investor_report.get_metrics()


@router.get("/latest")
async def get_latest_investor_report():
    """Get the most recent cryptographically sealed LP shareholder update letter."""
    return quarterly_investor_report.get_latest_report()


@router.post("/generate")
async def generate_quarterly_report(payload: GenerateReportRequest):
    """Compile and cryptographically seal the quarterly shareholder update letter."""
    return quarterly_investor_report.generate_report(
        quarter=payload.quarter,
        fiscal_year=payload.fiscal_year
    )
