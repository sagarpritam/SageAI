"""
SageAI 2.0 — Finding Model
Stores individual vulnerability findings linked to scans.
"""

import enum
import json
from datetime import datetime
from typing import Any, Optional

from sqlalchemy import DateTime, Float, ForeignKey, String, Text
from sqlalchemy import Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.utils.helpers import generate_uuid, utc_now


class FindingSeverity(str, enum.Enum):
    critical = "Critical"
    high = "High"
    medium = "Medium"
    low = "Low"
    info = "Info"


class FindingStatus(str, enum.Enum):
    new = "new"
    confirmed = "confirmed"
    in_progress = "in_progress"
    fixed = "fixed"
    accepted_risk = "accepted_risk"
    false_positive = "false_positive"
    reopened = "reopened"


class Finding(Base):
    __tablename__ = "findings"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=generate_uuid)
    scan_id: Mapped[str] = mapped_column(
        String, ForeignKey("scans.id", ondelete="CASCADE"), nullable=False, index=True
    )

    # Core details
    title: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    severity: Mapped[FindingSeverity] = mapped_column(
        SAEnum(FindingSeverity), default=FindingSeverity.low, nullable=False, index=True
    )
    cvss_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)

    # Lifecycle management
    status: Mapped[FindingStatus] = mapped_column(
        SAEnum(FindingStatus), default=FindingStatus.new, nullable=False, index=True
    )
    assigned_to: Mapped[Optional[str]] = mapped_column(
        String, nullable=True
    )  # User email or ID
    resolved_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    # Context
    asset_identified: Mapped[Optional[str]] = mapped_column(
        String, nullable=True
    )  # URL, endpoint, or IP where found
    remediation_steps: Mapped[Optional[str]] = mapped_column(
        Text, nullable=True
    )  # Markdown instructions for fix

    # Optional metadata (JSON stored as text)
    evidence: Mapped[Optional[str]] = mapped_column(
        Text, nullable=True
    )  # Raw request/response snippet

    # Timestamps
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now
    )

    # Relationship
    scan = relationship("Scan", back_populates="db_findings")

    @classmethod
    def from_scan_result(
        cls, scan_id: str, target: str, data: dict[str, Any]
    ) -> "Finding":
        """Build a Finding row consistently from a normalized/raw scan finding dict."""
        raw_evidence = data.get("evidence")
        if raw_evidence is None and (data.get("missing_headers") or data.get("data")):
            raw_evidence = json.dumps(
                {
                    k: v
                    for k, v in (
                        ("missing_headers", data.get("missing_headers")),
                        ("data", data.get("data")),
                    )
                    if v is not None
                },
                default=str,
            )
        elif isinstance(raw_evidence, (dict, list)):
            raw_evidence = json.dumps(raw_evidence, default=str)

        raw_remediation = (
            data.get("remediation_steps")
            or data.get("recommendation")
            or data.get("remediation")
        )
        if isinstance(raw_remediation, list):
            remediation_text = "\n".join(str(step) for step in raw_remediation)
        elif isinstance(raw_remediation, str):
            remediation_text = raw_remediation
        else:
            remediation_text = None

        cvss_raw = data.get("cvss_score")
        if cvss_raw is None:
            cvss_raw = data.get("cvss")

        return cls(
            scan_id=scan_id,
            title=str(data.get("title") or data.get("type") or "Unknown Vulnerability"),
            description=str(data.get("description") or data.get("detail") or ""),
            severity=str(data.get("severity") or "Low").capitalize(),
            cvss_score=float(cvss_raw) if cvss_raw is not None else 0.0,
            asset_identified=str(data.get("target") or target),
            remediation_steps=remediation_text,
            evidence=str(raw_evidence) if raw_evidence is not None else None,
        )
