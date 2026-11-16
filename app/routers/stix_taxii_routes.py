"""
FastAPI Router for SageAI STIX 2.1 Threat Package & TAXII 2.1 Feed Publisher Engine.
Exposes STIX 2.1 bundle export, TAXII 2.1 discovery & collections, and enterprise SIEM/SOAR broadcast.
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

from app.services.intelligence.stix_taxii_publisher import stix_taxii_publisher

router = APIRouter(
    tags=["STIX/TAXII 2.1 Feed Publisher & SIEM Syndication"],
)


class BroadcastRequest(BaseModel):
    destinations: Optional[List[str]] = Field(
        None,
        description="Optional list of destination SIEM names (Splunk, Microsoft Sentinel, Cortex XSOAR)",
    )


@router.get("/api/intelligence/stix/bundle")
async def get_stix_bundle(
    actor: Optional[str] = Query(None, description="Optional actor filter for STIX bundle generation"),
) -> Dict[str, Any]:
    """Retrieve full OASIS STIX 2.1 compliant intelligence bundle from adversary link graph."""
    try:
        return stix_taxii_publisher.get_stix_bundle(actor_filter=actor)
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to generate STIX 2.1 bundle: {str(e)}"
        )


@router.post("/api/intelligence/stix/broadcast")
async def broadcast_stix_bundle(
    payload: Optional[BroadcastRequest] = None,
) -> Dict[str, Any]:
    """Broadcast STIX 2.1 intelligence package to enterprise SIEM/SOAR clusters (Splunk, Sentinel, XSOAR)."""
    try:
        destinations = payload.destinations if payload else None
        return stix_taxii_publisher.broadcast_stix_bundle(destinations=destinations)
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to broadcast STIX bundle: {str(e)}"
        )


@router.get("/api/intelligence/taxii/collections")
async def get_taxii_collections() -> Dict[str, Any]:
    """TAXII 2.1 Collections endpoint exposing available threat intelligence streams."""
    try:
        return stix_taxii_publisher.get_taxii_collections()
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to fetch TAXII collections: {str(e)}"
        )


@router.get("/api/intelligence/taxii/discovery")
async def get_taxii_discovery() -> Dict[str, Any]:
    """TAXII 2.1 Server Discovery root endpoint."""
    try:
        return {
            "title": "SageAI Sovereign Threat Intelligence TAXII Server",
            "description": "TAXII 2.1 API Root for enterprise SIEM/SOAR clusters",
            "contact": "soc@sageai.security",
            "default": "/api/intelligence/taxii/v21/",
            "api_roots": ["/api/intelligence/taxii/v21/"],
        }
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to fetch TAXII discovery: {str(e)}"
        )
