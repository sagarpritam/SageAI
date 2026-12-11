import hashlib
import re
from datetime import datetime
from typing import Any, List, Optional, Union
from urllib.parse import urlparse

from pydantic import BaseModel, ConfigDict, Field, HttpUrl

FINDING_SCHEMA_VERSION = "2.0"

_PORT_RE = re.compile(r"\bport\s+(\d{1,5})\b", re.IGNORECASE)
_IP_RE = re.compile(r"\b(\d{1,3}(?:\.\d{1,3}){3})\b")


def _normalize_target_identity(target: str) -> str:
    raw = (target or "").strip().lower()
    if not raw:
        return ""
    if "://" in raw:
        parsed = urlparse(raw)
        host = (parsed.netloc or parsed.path).lower()
        path = parsed.path.rstrip("/") if parsed.netloc else ""
        return f"{host}{path}"
    return raw.rstrip("/")


def _extract_stable_location(
    finding_type: str, data: Optional[dict[str, Any]] = None
) -> str:
    if not data:
        return ""
    explicit = data.get("location") or data.get("endpoint") or data.get("port")
    if explicit is not None and str(explicit).strip():
        return str(explicit).strip().lower()

    text = str(data.get("detail") or data.get("description") or "")
    kind_lower = finding_type.lower()
    if "port" in kind_lower:
        m = _PORT_RE.search(text)
        if m:
            return f"port:{m.group(1)}"
    if "dns_reverse" in kind_lower or "dns_no_reverse" in kind_lower:
        m = _IP_RE.search(text)
        if m:
            return f"ip:{m.group(1)}"
    return ""


def compute_finding_fingerprint(
    finding_type: str,
    target: str = "",
    *,
    title: str = "",
    location: str = "",
) -> str:
    """Compute a deterministic stable identifier for deduplication and rescan diffs."""
    canonical_kind = (finding_type or title or "unknown_finding").strip().lower()
    canonical_target = _normalize_target_identity(target)
    canonical_loc = (location or "").strip().lower()
    seed = f"{canonical_kind}|{canonical_target}|{canonical_loc}"
    return f"fp_{hashlib.sha256(seed.encode('utf-8')).hexdigest()[:20]}"


def enrich_finding_contract(
    item: dict[str, Any], *, default_target: str = ""
) -> dict[str, Any]:
    """Attach standardized Phase 2 finding schema fields without stripping raw evidence."""
    enriched = dict(item)
    finding_type = str(
        enriched.get("type")
        or enriched.get("name")
        or enriched.get("title")
        or "Unknown Vulnerability"
    )
    target = str(
        enriched.get("affected_asset") or enriched.get("target") or default_target or ""
    )
    location = _extract_stable_location(finding_type, enriched)

    enriched.setdefault("schema_version", FINDING_SCHEMA_VERSION)
    if target and not enriched.get("affected_asset"):
        enriched["affected_asset"] = target
    if not enriched.get("fingerprint"):
        enriched["fingerprint"] = compute_finding_fingerprint(
            finding_type,
            target,
            title=str(enriched.get("title") or enriched.get("name") or ""),
            location=location,
        )
    if not enriched.get("remediation") and enriched.get("recommendation"):
        enriched["remediation"] = enriched["recommendation"]
    return enriched


class ScanRequest(BaseModel):
    """Scan request body."""

    target: HttpUrl = Field(..., description="Target URL to scan")
    idempotency_key: Optional[str] = Field(
        None, description="Client idempotency key to prevent duplicate scans"
    )
    async_mode: bool = Field(
        False, description="If True, dispatches to worker fleet and returns immediately"
    )
    deep_scan: bool = Field(
        False, description="Enable deep network template and port scans"
    )
    allow_active_probes: bool = Field(
        False,
        description="Explicit opt-in for active XSS/SQLi probing (requires verified domain ownership)",
    )

    model_config = ConfigDict(extra="ignore")


class Vulnerability(BaseModel):
    """Standardized versioned finding schema (v2.0)."""

    schema_version: str = FINDING_SCHEMA_VERSION
    fingerprint: Optional[str] = None
    type: str
    description: Optional[str] = None
    severity: str
    missing_headers: Optional[List[str]] = None
    source: Optional[str] = None
    sources: Optional[List[str]] = None
    evidence: Optional[Any] = None
    evidence_type: Optional[str] = None
    confidence: Optional[Union[str, float, int]] = None
    affected_asset: Optional[str] = None
    collected_at: Optional[Any] = None
    remediation: Optional[str] = None
    recommendation: Optional[str] = None
    advisory: Optional[bool] = None
    advisory_notice: Optional[str] = None

    model_config = ConfigDict(extra="allow")


class RiskSummary(BaseModel):
    """Aggregated risk score."""

    risk_score: int
    risk_level: str
    total_findings: int


class ScanResponse(BaseModel):
    """Full scan result returned to client."""

    id: str
    target: str
    status: str
    timestamp: datetime
    findings: List[Vulnerability]
    analyzed_findings: Optional[List[dict]] = None
    risk_summary: RiskSummary
    is_authorized: bool = False
    report: Optional[dict] = None
    graph: Optional[dict] = None


class ScanListItem(BaseModel):
    """Summary item for scan listing."""

    id: str
    target: str
    status: str
    risk_score: int
    risk_level: str
    is_authorized: bool = False
    created_at: datetime


class ScanJobContract(BaseModel):
    """Validated scan execution contract shared by API, FleetManager, and Celery."""

    scan_id: str = Field(..., min_length=1)
    organization_id: str = Field(..., min_length=1)
    target: str = Field(..., min_length=1)
    scan_type: str = "full"
    deep_scan: bool = False
    allow_active_probes: bool = False
    idempotency_key: Optional[str] = None
