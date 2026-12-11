"""AI Analyzer Agent — deduplicates, validates, and prioritizes scan findings.

All AI-generated triage reasoning and remediation suggestions are schema-validated
via Pydantic, explicitly tagged as advisory (``advisory=True``), and preserve
underlying raw scanner/OSINT evidence verbatim.
"""

import json
import logging
from typing import Any, Dict, List, Literal, Optional

from pydantic import BaseModel, Field

from app.schemas.scan import enrich_finding_contract
from app.services.ai_service import call_llm

logger = logging.getLogger(__name__)

_BATCH_SIZE = 25
_SEVERITY_RANK = {"critical": 5, "high": 4, "medium": 3, "low": 2, "info": 1}
_SEVERITY_SCORES = {"critical": 9, "high": 7, "medium": 5, "low": 3, "info": 1}
_ADVISORY_NOTICE = "AI-generated advisory triage; verify against underlying evidence before remediation."


class AnalyzedFinding(BaseModel):
    index: int = Field(
        ge=0,
        description="The exact integer index (0-based) of the finding from the input batch",
    )
    name: str = Field(min_length=1, description="The name of the vulnerability")
    severity: Literal["Info", "Low", "Medium", "High", "Critical"] = Field(
        description="Normalized severity level"
    )
    priority: int = Field(
        ge=1,
        le=10,
        description="Priority score 1-10 based on exploitability and impact",
    )
    reason: str = Field(
        min_length=1,
        description="Advisory reasoning on exploitability vs false positive",
    )
    advisory_remediation: Optional[str] = Field(
        default=None, description="Optional advisory remediation guidance"
    )


class AnalyzerResponse(BaseModel):
    findings: List[AnalyzedFinding]


def deduplicate_findings(
    raw_findings: List[Dict[str, Any]], *, target: str = ""
) -> List[Dict[str, Any]]:
    """Deduplicate findings using stable fingerprints while preserving source provenance."""
    deduped: Dict[str, Dict[str, Any]] = {}
    for item in raw_findings:
        enriched = enrich_finding_contract(item, default_target=target)
        key = str(enriched["fingerprint"])

        source = str(enriched.get("source") or enriched.get("module") or "scanner")
        if key not in deduped:
            copy = dict(enriched)
            existing_sources = list(copy.get("sources") or [])
            if source not in existing_sources:
                existing_sources.append(source)
            copy["sources"] = existing_sources
            deduped[key] = copy
        else:
            existing = deduped[key]
            sources = list(existing.get("sources") or [])
            if source not in sources:
                sources.append(source)
            existing["sources"] = sources

            # Promote confirmed probe provenance when merging with inferred OSINT detections
            if enriched.get("confidence") == "confirmed" or (
                enriched.get("evidence_type") == "confirmed_probe"
            ):
                existing["confidence"] = "confirmed"
                existing["evidence_type"] = "confirmed_probe"
            if not existing.get("evidence") and enriched.get("evidence"):
                existing["evidence"] = enriched["evidence"]

            # Keep highest reported severity when merging duplicate detections
            cur_sev = str(existing.get("severity") or "info").lower()
            new_sev = str(enriched.get("severity") or "info").lower()
            if _SEVERITY_RANK.get(new_sev, 0) > _SEVERITY_RANK.get(cur_sev, 0):
                existing["severity"] = enriched.get(
                    "severity", existing.get("severity")
                )

    return list(deduped.values())


def _build_fallback_item(f: Dict[str, Any]) -> Dict[str, Any]:
    name = f.get("name", f.get("type", "Unknown"))
    sev = str(f.get("severity", "info")).lower()
    if sev not in _SEVERITY_SCORES:
        sev = "info"

    merged = dict(f)
    merged.update(
        {
            "priority": _SEVERITY_SCORES.get(sev, 1),
            "reason": (
                f"Auto-scored based on reported severity ({sev}). Manual review recommended."
            ),
            "name": name,
            "severity": sev.capitalize(),
            "advisory": True,
            "advisory_notice": _ADVISORY_NOTICE,
            "evidence_preserved": True,
        }
    )
    return merged


def _fallback_analysis(raw_findings: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Generate a basic deterministic analysis when the LLM is unavailable."""
    return [_build_fallback_item(f) for f in raw_findings]


def analyze_findings(
    raw_findings: List[Dict[str, Any]], *, target: str = ""
) -> List[Dict[str, Any]]:
    """Deduplicate and analyze raw vulnerability findings using schema-validated AI.

    Preserves underlying raw evidence, marks AI output as advisory, and falls back
    deterministically per-batch or per-item if the LLM is unavailable or omits items.
    """
    if not raw_findings:
        return []

    unique_findings = deduplicate_findings(raw_findings, target=target)
    logger.info(
        "Starting AI Analyzer Agent — %d unique finding(s) (from %d raw)",
        len(unique_findings),
        len(raw_findings),
    )

    system_prompt = (
        "You are an elite cybersecurity analyst and threat intelligence expert.\n"
        "Review automated vulnerability scan findings and determine actual risk.\n"
        "Filter out false positives. Prioritize by true severity and exploitability.\n"
        "Do not fabricate evidence; keep reasoning grounded in the provided finding.\n"
        "Provide a priority score (1-10) and clear advisory reasoning."
    )

    all_analyzed: List[Dict[str, Any]] = []

    for i in range(0, len(unique_findings), _BATCH_SIZE):
        batch = unique_findings[i : i + _BATCH_SIZE]
        indexed_batch = [{"index": idx, **f} for idx, f in enumerate(batch)]

        user_prompt = (
            f"Analyze these raw scan findings (batch {i // _BATCH_SIZE + 1}):\n\n"
            f"{json.dumps(indexed_batch, indent=2, default=str)}\n\n"
            "Return structured analysis. MUST include the EXACT 'index' provided for each finding."
        )

        try:
            response = call_llm(
                prompt=user_prompt,
                system_prompt=system_prompt,
                response_model=AnalyzerResponse,
            )
            validated = AnalyzerResponse.model_validate(response)
            seen_indices: set[int] = set()

            for analysis in validated.findings:
                if (
                    0 <= analysis.index < len(batch)
                    and analysis.index not in seen_indices
                ):
                    seen_indices.add(analysis.index)
                    orig = batch[analysis.index]
                    merged = dict(orig)
                    merged.update(
                        {
                            "priority": analysis.priority,
                            "reason": analysis.reason,
                            "severity": analysis.severity,
                            "name": analysis.name,
                            "advisory": True,
                            "advisory_notice": _ADVISORY_NOTICE,
                            "evidence_preserved": True,
                        }
                    )
                    if analysis.advisory_remediation and not merged.get(
                        "recommendation"
                    ):
                        merged["recommendation"] = analysis.advisory_remediation
                    all_analyzed.append(merged)

            # Ensure any index omitted by the LLM still receives fallback coverage
            for idx, orig in enumerate(batch):
                if idx not in seen_indices:
                    all_analyzed.append(_build_fallback_item(orig))

            logger.info(
                "AI Analyzer processed batch %d — %d finding(s)",
                i // _BATCH_SIZE + 1,
                len(validated.findings),
            )
        except Exception as exc:
            logger.warning(
                "Analyzer LLM failed on batch %d: %s — using fallback",
                i // _BATCH_SIZE + 1,
                exc,
            )
            all_analyzed.extend(_fallback_analysis(batch))

    logger.info("AI Analyzer finished — %d total finding(s)", len(all_analyzed))
    return all_analyzed
