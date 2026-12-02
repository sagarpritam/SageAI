"""Phase 4 Growth Engine & Telemetry Data Moat SQLAlchemy models."""

from datetime import datetime
from typing import Optional

from sqlalchemy import Boolean, DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
from app.utils.helpers import generate_uuid, utc_now


class ExploitVerificationOutcome(Base):
    """Records verified exploitability vs false-positive outcomes to train/rank model routing."""

    __tablename__ = "exploit_verification_outcomes"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=generate_uuid)
    organization_id: Mapped[str] = mapped_column(
        String, nullable=False, index=True, default="system"
    )
    scan_id: Mapped[Optional[str]] = mapped_column(String, nullable=True, index=True)
    finding_id: Mapped[Optional[str]] = mapped_column(String, nullable=True, index=True)
    vulnerability_type: Mapped[str] = mapped_column(String, nullable=False, index=True)
    severity: Mapped[str] = mapped_column(String, nullable=False, default="MEDIUM")
    provider: Mapped[str] = mapped_column(
        String, nullable=False, default="anthropic", index=True
    )
    model: Mapped[str] = mapped_column(
        String, nullable=False, default="claude-3-7-sonnet"
    )
    poc_verified: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    is_false_positive: Mapped[bool] = mapped_column(
        Boolean, default=False, nullable=False
    )
    verification_method: Mapped[str] = mapped_column(
        String, nullable=False, default="human_triage"
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now, index=True
    )


class PatchOutcomeFeedback(Base):
    """Records SagePatch CI pass, merge-without-edits, and rejection feedback for model feedback."""

    __tablename__ = "patch_outcome_feedback"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=generate_uuid)
    organization_id: Mapped[str] = mapped_column(
        String, nullable=False, index=True, default="system"
    )
    patch_id: Mapped[str] = mapped_column(String, nullable=False, index=True)
    vulnerability_type: Mapped[str] = mapped_column(String, nullable=False, index=True)
    provider: Mapped[str] = mapped_column(
        String, nullable=False, default="anthropic", index=True
    )
    model: Mapped[str] = mapped_column(
        String, nullable=False, default="claude-3-7-sonnet"
    )
    sandbox_passed: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    ci_passed: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    merged_without_edits: Mapped[bool] = mapped_column(
        Boolean, default=False, nullable=False
    )
    edited_before_merge: Mapped[bool] = mapped_column(
        Boolean, default=False, nullable=False
    )
    rejected: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    diff_lines: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now, index=True
    )


class RepoSecurityGrade(Base):
    """Cached public security grade for repos verified through SageAI CI Gate for public SVG badges."""

    __tablename__ = "repo_security_grades"

    repository: Mapped[str] = mapped_column(String, primary_key=True)
    organization_id: Mapped[str] = mapped_column(String, nullable=False, index=True)
    grade: Mapped[str] = mapped_column(String, nullable=False, default="A")
    score: Mapped[int] = mapped_column(Integer, nullable=False, default=95)
    findings_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    commit_sha: Mapped[str] = mapped_column(String, nullable=False, default="")
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now, onupdate=utc_now
    )
