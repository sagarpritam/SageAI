"""PostgreSQL operational persistence models for Phase 3.

Replaces in-memory singletons with durable, tenant-scoped database storage for:
- Security incidents & SOAR containment actions (security_incidents)
- Deception canary tokens & intrusion telemetry (deception_canary_tokens, deception_events)
- Per-organization LLM FinOps token & spend ledgers (org_llm_usage)
- Dead-Letter Queue entries for failed scans & webhook deliveries (dead_letter_jobs)
"""

from datetime import datetime
from typing import Optional

from sqlalchemy import Boolean, DateTime, Float, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
from app.utils.helpers import generate_uuid, utc_now


class SecurityIncident(Base):
    """Durable SOAR security incident and containment action log."""

    __tablename__ = "security_incidents"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    organization_id: Mapped[str] = mapped_column(
        String, nullable=False, index=True, default="system"
    )
    title: Mapped[str] = mapped_column(String, nullable=False)
    severity: Mapped[str] = mapped_column(String, nullable=False, default="MEDIUM")
    status: Mapped[str] = mapped_column(
        String, nullable=False, default="OPEN", index=True
    )
    source: Mapped[str] = mapped_column(String, nullable=False, default="SOAR")
    details_json: Mapped[str] = mapped_column(Text, nullable=False, default="{}")
    suggested_actions_json: Mapped[str] = mapped_column(
        Text, nullable=False, default="[]"
    )
    executed_actions_json: Mapped[str] = mapped_column(
        Text, nullable=False, default="[]"
    )
    ai_summary: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now, index=True
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now, onupdate=utc_now
    )


class CanaryTokenRecord(Base):
    """Persistent canary honeytoken deployed for breach detection."""

    __tablename__ = "deception_canary_tokens"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    organization_id: Mapped[str] = mapped_column(
        String, nullable=False, index=True, default="system"
    )
    token_type: Mapped[str] = mapped_column(String, nullable=False, default="api_key")
    label: Mapped[str] = mapped_column(String, nullable=False)
    canary_value: Mapped[str] = mapped_column(
        String, nullable=False, unique=True, index=True
    )
    secret_component: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    triggered: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    trigger_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    last_triggered_by: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    last_triggered_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now, index=True
    )


class DeceptionEventRecord(Base):
    """Persistent deception decoy hit or compromised canary alert event."""

    __tablename__ = "deception_events"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    organization_id: Mapped[str] = mapped_column(
        String, nullable=False, index=True, default="system"
    )
    event_type: Mapped[str] = mapped_column(String, nullable=False)
    severity: Mapped[str] = mapped_column(String, nullable=False, default="CRITICAL")
    path: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    source_ip: Mapped[str] = mapped_column(String, nullable=False)
    user_agent: Mapped[str] = mapped_column(String, nullable=False, default="unknown")
    fingerprint: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    label: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    token_id: Mapped[Optional[str]] = mapped_column(String, nullable=True, index=True)
    payload_json: Mapped[str] = mapped_column(Text, nullable=False, default="{}")
    threat_verdict: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now, index=True
    )


class OrgLLMUsage(Base):
    """Per-organization LLM token and USD spend quota ledger."""

    __tablename__ = "org_llm_usage"

    organization_id: Mapped[str] = mapped_column(String, primary_key=True)
    prompt_tokens: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    completion_tokens: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    request_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    total_cost_usd: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    monthly_budget_usd: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    period_start: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now, onupdate=utc_now
    )


class DeadLetterJob(Base):
    """Dead-Letter Queue storage for failed async scans and exhausted webhook deliveries."""

    __tablename__ = "dead_letter_jobs"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=generate_uuid)
    queue_name: Mapped[str] = mapped_column(String, nullable=False, index=True)
    job_type: Mapped[str] = mapped_column(String, nullable=False)
    organization_id: Mapped[str] = mapped_column(
        String, nullable=False, index=True, default="system"
    )
    payload_json: Mapped[str] = mapped_column(Text, nullable=False, default="{}")
    error_message: Mapped[str] = mapped_column(Text, nullable=False)
    attempts: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    status: Mapped[str] = mapped_column(
        String, nullable=False, default="pending", index=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now, index=True
    )
    last_attempt_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now
    )
    resolved_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
