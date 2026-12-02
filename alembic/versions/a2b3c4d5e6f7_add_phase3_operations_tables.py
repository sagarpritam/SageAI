"""Add Phase 3 operational persistence tables.

Revision ID: a2b3c4d5e6f7
Revises: f1a2b3c4d5e6
Create Date: 2026-12-02 11:45:00.000000
"""

from typing import Sequence, Union

import sqlalchemy as sa

from alembic import op

revision: str = "a2b3c4d5e6f7"
down_revision: Union[str, None] = "f1a2b3c4d5e6"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def _has_table(name: str) -> bool:
    bind = op.get_bind()
    return sa.inspect(bind).has_table(name)


def upgrade() -> None:
    if not _has_table("security_incidents"):
        op.create_table(
            "security_incidents",
            sa.Column("id", sa.String(), nullable=False),
            sa.Column("organization_id", sa.String(), nullable=False),
            sa.Column("title", sa.String(), nullable=False),
            sa.Column("severity", sa.String(), nullable=False),
            sa.Column("status", sa.String(), nullable=False),
            sa.Column("source", sa.String(), nullable=False),
            sa.Column("details_json", sa.Text(), nullable=False),
            sa.Column("suggested_actions_json", sa.Text(), nullable=False),
            sa.Column("executed_actions_json", sa.Text(), nullable=False),
            sa.Column("ai_summary", sa.Text(), nullable=True),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
            sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
            sa.PrimaryKeyConstraint("id"),
        )
        op.create_index("ix_security_incidents_organization_id", "security_incidents", ["organization_id"])
        op.create_index("ix_security_incidents_status", "security_incidents", ["status"])
        op.create_index("ix_security_incidents_created_at", "security_incidents", ["created_at"])

    if not _has_table("deception_canary_tokens"):
        op.create_table(
            "deception_canary_tokens",
            sa.Column("id", sa.String(), nullable=False),
            sa.Column("organization_id", sa.String(), nullable=False),
            sa.Column("token_type", sa.String(), nullable=False),
            sa.Column("label", sa.String(), nullable=False),
            sa.Column("canary_value", sa.String(), nullable=False),
            sa.Column("secret_component", sa.String(), nullable=True),
            sa.Column("triggered", sa.Boolean(), nullable=False),
            sa.Column("trigger_count", sa.Integer(), nullable=False),
            sa.Column("last_triggered_by", sa.String(), nullable=True),
            sa.Column("last_triggered_at", sa.DateTime(timezone=True), nullable=True),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
            sa.PrimaryKeyConstraint("id"),
        )
        op.create_index("ix_deception_canary_tokens_organization_id", "deception_canary_tokens", ["organization_id"])
        op.create_index("ix_deception_canary_tokens_canary_value", "deception_canary_tokens", ["canary_value"], unique=True)
        op.create_index("ix_deception_canary_tokens_created_at", "deception_canary_tokens", ["created_at"])

    if not _has_table("deception_events"):
        op.create_table(
            "deception_events",
            sa.Column("id", sa.String(), nullable=False),
            sa.Column("organization_id", sa.String(), nullable=False),
            sa.Column("event_type", sa.String(), nullable=False),
            sa.Column("severity", sa.String(), nullable=False),
            sa.Column("path", sa.String(), nullable=True),
            sa.Column("source_ip", sa.String(), nullable=False),
            sa.Column("user_agent", sa.String(), nullable=False),
            sa.Column("fingerprint", sa.String(), nullable=True),
            sa.Column("label", sa.String(), nullable=True),
            sa.Column("token_id", sa.String(), nullable=True),
            sa.Column("payload_json", sa.Text(), nullable=False),
            sa.Column("threat_verdict", sa.Text(), nullable=True),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
            sa.PrimaryKeyConstraint("id"),
        )
        op.create_index("ix_deception_events_organization_id", "deception_events", ["organization_id"])
        op.create_index("ix_deception_events_token_id", "deception_events", ["token_id"])
        op.create_index("ix_deception_events_created_at", "deception_events", ["created_at"])

    if not _has_table("org_llm_usage"):
        op.create_table(
            "org_llm_usage",
            sa.Column("organization_id", sa.String(), nullable=False),
            sa.Column("prompt_tokens", sa.Integer(), nullable=False),
            sa.Column("completion_tokens", sa.Integer(), nullable=False),
            sa.Column("request_count", sa.Integer(), nullable=False),
            sa.Column("total_cost_usd", sa.Float(), nullable=False),
            sa.Column("monthly_budget_usd", sa.Float(), nullable=True),
            sa.Column("period_start", sa.DateTime(timezone=True), nullable=False),
            sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
            sa.PrimaryKeyConstraint("organization_id"),
        )

    if not _has_table("dead_letter_jobs"):
        op.create_table(
            "dead_letter_jobs",
            sa.Column("id", sa.String(), nullable=False),
            sa.Column("queue_name", sa.String(), nullable=False),
            sa.Column("job_type", sa.String(), nullable=False),
            sa.Column("organization_id", sa.String(), nullable=False),
            sa.Column("payload_json", sa.Text(), nullable=False),
            sa.Column("error_message", sa.Text(), nullable=False),
            sa.Column("attempts", sa.Integer(), nullable=False),
            sa.Column("status", sa.String(), nullable=False),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
            sa.Column("last_attempt_at", sa.DateTime(timezone=True), nullable=False),
            sa.Column("resolved_at", sa.DateTime(timezone=True), nullable=True),
            sa.PrimaryKeyConstraint("id"),
        )
        op.create_index("ix_dead_letter_jobs_queue_name", "dead_letter_jobs", ["queue_name"])
        op.create_index("ix_dead_letter_jobs_organization_id", "dead_letter_jobs", ["organization_id"])
        op.create_index("ix_dead_letter_jobs_status", "dead_letter_jobs", ["status"])
        op.create_index("ix_dead_letter_jobs_created_at", "dead_letter_jobs", ["created_at"])


def downgrade() -> None:
    for table in (
        "dead_letter_jobs",
        "org_llm_usage",
        "deception_events",
        "deception_canary_tokens",
        "security_incidents",
    ):
        if _has_table(table):
            op.drop_table(table)
