"""
FastAPI Routes for Autonomous SOC Incident Response & IR Reports.
"""

from typing import List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.soc.soc_incident_escalation import soc_escalation_engine

router = APIRouter(prefix="/api/soc/escalation", tags=["SOC Incident Escalation"])


class TriggerEscalationRequest(BaseModel):
    title: str
    severity: str = "CRITICAL"
    target_asset: str
    threat_actor: str
    mitre_techniques: List[str] = ["T1110.003"]
    containment_latency_ms: float = 8.8
    ebpf_rule_applied: str = "XDP_DYNAMIC_CLAMP_V9"


@router.get("/incidents")
async def list_soc_incidents():
    """List recent SOC incidents with PagerDuty and Slack broadcast telemetry."""
    return soc_escalation_engine.list_incidents()


@router.get("/metrics")
async def get_soc_escalation_metrics():
    """Get SOC response metrics, mean containment latency, and SLA compliance."""
    return soc_escalation_engine.get_metrics()


@router.post("/trigger")
async def trigger_soc_escalation(payload: TriggerEscalationRequest):
    """Trigger an automated SOC incident escalation, PagerDuty sev-1 alert, and Slack post."""
    record = soc_escalation_engine.trigger_escalation(
        title=payload.title,
        severity=payload.severity,
        target_asset=payload.target_asset,
        threat_actor=payload.threat_actor,
        mitre_techniques=payload.mitre_techniques,
        containment_latency_ms=payload.containment_latency_ms,
        ebpf_rule_applied=payload.ebpf_rule_applied,
    )
    return record


@router.get("/report/{incident_id}")
async def get_post_incident_report(incident_id: str):
    """Generate or retrieve a NIST SP 800-61 Rev. 2 Post-Incident Report."""
    report = soc_escalation_engine.generate_ir_report(incident_id)
    return report
