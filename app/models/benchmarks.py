"""Phase 5 Enterprise Trust & Benchmark Models (Benchmark Runs & SCIM Directory Identities)."""

from datetime import datetime
from typing import Optional

from sqlalchemy import Boolean, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
from app.utils.helpers import generate_uuid, utc_now


class BenchmarkRunRecord(Base):
    """Persisted verification run against OWASP Benchmark, Juice Shop, or SWE-bench-Security."""

    __tablename__ = "benchmark_runs"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=generate_uuid)
    suite_name: Mapped[str] = mapped_column(String, nullable=False, index=True)
    total_cases: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    true_positives: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    false_positives: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    false_negatives: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    precision: Mapped[float] = mapped_column(Float, nullable=False, default=1.0)
    recall: Mapped[float] = mapped_column(Float, nullable=False, default=1.0)
    f1_score: Mapped[float] = mapped_column(Float, nullable=False, default=1.0)
    mttr_seconds: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    patch_compile_pass_rate: Mapped[float] = mapped_column(
        Float, nullable=False, default=1.0
    )
    details_json: Mapped[str] = mapped_column(Text, nullable=False, default="{}")
    executed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now, index=True
    )


class SCIMIdentity(Base):
    """RFC 7643/7644 SCIM v2.0 external IdP directory link for tenant users."""

    __tablename__ = "scim_identities"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=generate_uuid)
    organization_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("organizations.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    user_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        unique=True,
        index=True,
    )
    external_id: Mapped[str] = mapped_column(String, nullable=False, index=True)
    user_name: Mapped[str] = mapped_column(String, nullable=False, index=True)
    display_name: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utc_now, onupdate=utc_now
    )
