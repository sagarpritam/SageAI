"""
Deception & Honeypot Management API Routes.

Fulfills Pillar V of the Master Plan.
"""

from typing import Optional

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user, resolve_org_id
from app.services.deception.honeypot_service import honeypot_service
from app.services.incident_response.soar_engine import soar_engine

router = APIRouter(prefix="/deception", tags=["Deception & Honeypots"])


class CanaryTokenCreateRequest(BaseModel):
    token_type: str = Field(
        "api_key", description="api_key, aws_key, jwt_token, db_uri, dns_token"
    )
    label: str = Field(
        "Production Database API Key", description="Description/location of lure"
    )


class DecoyHitRequest(BaseModel):
    path: str
    source_ip: str
    user_agent: Optional[str] = "unknown"
    payload: Optional[str] = None


class ExerciseTokenRequest(BaseModel):
    token_value: str
    source_ip: Optional[str] = "203.0.113.19"
    user_agent: Optional[str] = "curl/7.88.1"


class SimulateAttackRequest(BaseModel):
    decoy_path: Optional[str] = "/.env"
    attacker_ip: Optional[str] = "198.51.100.42"


@router.get("/decoys")
async def list_decoys(current_user: dict = Depends(get_current_user)):
    """List all active deception decoy endpoints configured in SageAI."""
    return {
        "status": "success",
        "decoys": honeypot_service.get_decoy_endpoints(),
    }


@router.post("/canary")
async def create_canary_token(
    request: CanaryTokenCreateRequest,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Generate a high-fidelity canary credential (honey-token)."""
    org_id = resolve_org_id(current_user)
    token = await honeypot_service.async_generate_canary_token(
        db=db,
        token_type=request.token_type,
        label=request.label,
        org_id=org_id,
    )
    return {
        "status": "success",
        "canary_token": token,
    }


@router.get("/tokens")
async def list_canary_tokens(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List deployed canary tokens scoped to the tenant organization."""
    org_id = resolve_org_id(current_user)
    return {
        "status": "success",
        "tokens": await honeypot_service.async_list_canary_tokens(db=db, org_id=org_id),
    }


@router.post("/probe")
async def record_decoy_hit(
    request: DecoyHitRequest,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Record a detected probe on a decoy honeypot endpoint and escalate to SOAR."""
    org_id = resolve_org_id(current_user)
    event = await honeypot_service.async_record_decoy_hit(
        db=db,
        path=request.path,
        source_ip=request.source_ip,
        user_agent=request.user_agent or "unknown",
        payload=request.payload,
        org_id=org_id,
    )

    # Automatically create a Critical Incident in SOAR
    incident = await soar_engine.async_create_incident(
        db=db,
        title=f"Honeypot Decoy Hit on {request.path}",
        severity="CRITICAL",
        source="Honeypot Decoy Service",
        details=event,
        org_id=org_id,
    )

    return {
        "status": "alert_triggered",
        "event": event,
        "incident_id": incident["incident_id"],
    }


@router.post("/exercise-token")
async def exercise_canary_token(
    request: ExerciseTokenRequest,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Exercise an observed token to detect credential leakage."""
    org_id = resolve_org_id(current_user)
    alert = await honeypot_service.async_verify_canary_access(
        db=db,
        token_value=request.token_value,
        source_ip=request.source_ip or "203.0.113.19",
        user_agent=request.user_agent or "curl/7.88.1",
        org_id=org_id,
    )

    if not alert:
        return {
            "status": "not_canary",
            "message": "Token does not match any registered canary honeytokens.",
        }

    incident = await soar_engine.async_create_incident(
        db=db,
        title=f"Canary Token Compromised: {alert['label']}",
        severity="CRITICAL",
        source="Canary Honey-Token Verification",
        details=alert,
        org_id=org_id,
    )

    return {
        "status": "CANARY_COMPROMISED",
        "alert": alert,
        "incident_id": incident["incident_id"],
    }


@router.post("/simulate-attack")
async def simulate_deception_journey(
    request: SimulateAttackRequest,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    Executes a simulated attacker journey against the deception mesh to test
    automated detection, canary triggering, and SOAR containment.
    """
    org_id = resolve_org_id(current_user)
    result = await honeypot_service.async_simulate_attacker_journey(
        db=db,
        decoy_path=request.decoy_path or "/.env",
        attacker_ip=request.attacker_ip or "198.51.100.42",
        org_id=org_id,
    )
    return {
        "status": "success",
        "simulation": result,
    }


@router.get("/alerts")
async def get_deception_alerts(
    limit: int = 20,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Retrieve recent tenant-scoped deception alerts."""
    org_id = resolve_org_id(current_user)
    return {
        "status": "success",
        "alerts": await honeypot_service.async_get_recent_alerts(
            db=db, org_id=org_id, limit=limit
        ),
    }
