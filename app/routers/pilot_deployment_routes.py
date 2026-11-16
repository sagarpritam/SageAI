"""
FastAPI Router for SageAI Live Customer Pilot Deployment Packager.
Serves deployment configurations (Helm, Docker Compose, Kubernetes DaemonSet),
file downloads, and sensor heartbeat verification.
"""

from typing import Any, Dict
from fastapi import APIRouter, HTTPException
from fastapi.responses import PlainTextResponse

from app.services.deployment.pilot_deployment_packager import pilot_deployment_packager

router = APIRouter(
    prefix="/api/deployment/pilot-kits",
    tags=["Live Customer Pilot Deployment Packaging"],
)


@router.get("")
@router.get("/")
async def list_pilot_kits() -> Dict[str, Any]:
    """List all enterprise pilot deployment packages."""
    try:
        kits = pilot_deployment_packager.list_deployment_kits()
        return {
            "total_kits": len(kits),
            "pilot_kits": kits,
            "orchestration_engine": "SAGEAI_UNIVERSAL_DEPLOYER_v8.7",
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to list deployment kits: {str(e)}")


@router.get("/{lead_id}/download")
async def download_deployment_config(lead_id: str):
    """Download the raw deployment configuration file (YAML, JSON)."""
    kit = pilot_deployment_packager.get_deployment_kit(lead_id)
    if not kit:
        raise HTTPException(status_code=404, detail=f"Deployment kit '{lead_id}' not found.")

    media_type = "text/yaml" if kit["config_filename"].endswith((".yaml", ".yml")) else "application/json"

    return PlainTextResponse(
        content=kit["raw_config"],
        media_type=media_type,
        headers={
            "Content-Disposition": f'attachment; filename="{kit["config_filename"]}"'
        },
    )


@router.post("/{lead_id}/verify-ping")
async def verify_sensor_heartbeat_ping(lead_id: str) -> Dict[str, Any]:
    """Verify live sensor heartbeat reception and record proof in audit ledger."""
    try:
        result = pilot_deployment_packager.verify_sensor_heartbeat(lead_id)
        return {
            "status": "HEARTBEAT_VERIFIED",
            "telemetry": result,
            "message": f"Sensor mesh heartbeat confirmed for {result['company_name']} ({result['sensor_nodes_count']} nodes).",
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to verify heartbeat: {str(e)}")
