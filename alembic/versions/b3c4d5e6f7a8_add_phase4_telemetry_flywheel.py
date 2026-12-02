"""Add Phase 4 telemetry flywheel & security badge tables.

Revision ID: b3c4d5e6f7a8
Revises: a2b3c4d5e6f7
Create Date: 2026-12-02 12:10:00.000000
"""

from typing import Sequence, Union

import sqlalchemy as sa

from alembic import op

revision: str = "b3c4d5e6f7a8"
down_revision: Union[str, None] = "a2b3c4d5e6f7"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def _has_table(name: str) -> bool:
    return sa.inspect(op.get_bind()).has_table(name)


def upgrade() -> None:
    if not _has_table("exploit_verification_outcomes"):
        op.create_table(
            "exploit_verification_outcomes",
            sa.Column("id", sa.String(), nullable=False),
            sa.Column("organization_id", sa.String(), nullable=False),
            sa.Column("scan_id", sa.String(), nullable=True),
            sa.Column("finding_id", sa.String(), nullable=True),
            sa.Column("vulnerability_type", sa.String(), nullable=False),
            sa.Column("severity", sa.String(), nullable=False),
            sa.Column("provider", sa.String(), nullable=False),
            sa.Column("model", sa.String(), nullable=False),
            sa.Column("poc_verified", sa.Boolean(), nullable=False),
            sa.Column("is_false_positive", sa.Boolean(), nullable=False),
            sa.Column("verification_method", sa.String(), nullable=False),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
            sa.PrimaryKeyConstraint("id"),
        )
        op.create_index(
            "ix_exploit_verification_outcomes_organization_id",
            "exploit_verification_outcomes",
            ["organization_id"],
        )
        op.create_index(
            "ix_exploit_verification_outcomes_scan_id",
            "exploit_verification_outcomes",
            ["scan_id"],
        )
        op.create_index(
            "ix_exploit_verification_outcomes_finding_id",
            "exploit_verification_outcomes",
            ["finding_id"],
        )
        op.create_index(
            "ix_exploit_verification_outcomes_vulnerability_type",
            "exploit_verification_outcomes",
            ["vulnerability_type"],
        )
        op.create_index(
            "ix_exploit_verification_outcomes_provider",
            "exploit_verification_outcomes",
            ["provider"],
        )
        op.create_index(
            "ix_exploit_verification_outcomes_created_at",
            "exploit_verification_outcomes",
            ["created_at"],
        )

    if not _has_table("patch_outcome_feedback"):
        op.create_table(
            "patch_outcome_feedback",
            sa.Column("id", sa.String(), nullable=False),
            sa.Column("organization_id", sa.String(), nullable=False),
            sa.Column("patch_id", sa.String(), nullable=False),
            sa.Column("vulnerability_type", sa.String(), nullable=False),
            sa.Column("provider", sa.String(), nullable=False),
            sa.Column("model", sa.String(), nullable=False),
            sa.Column("sandbox_passed", sa.Boolean(), nullable=False),
            sa.Column("ci_passed", sa.Boolean(), nullable=False),
            sa.Column("merged_without_edits", sa.Boolean(), nullable=False),
            sa.Column("edited_before_merge", sa.Boolean(), nullable=False),
            sa.Column("rejected", sa.Boolean(), nullable=False),
            sa.Column("diff_lines", sa.Integer(), nullable=False),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
            sa.PrimaryKeyConstraint("id"),
        )
        op.create_index(
            "ix_patch_outcome_feedback_organization_id",
            "patch_outcome_feedback",
            ["organization_id"],
        )
        op.create_index(
            "ix_patch_outcome_feedback_patch_id",
            "patch_outcome_feedback",
            ["patch_id"],
        )
        op.create_index(
            "ix_patch_outcome_feedback_vulnerability_type",
            "patch_outcome_feedback",
            ["vulnerability_type"],
        )
        op.create_index(
            "ix_patch_outcome_feedback_provider",
            "patch_outcome_feedback",
            ["provider"],
        )
        op.create_index(
            "ix_patch_outcome_feedback_created_at",
            "patch_outcome_feedback",
            ["created_at"],
        )

    if not _has_table("repo_security_grades"):
        op.create_table(
            "repo_security_grades",
            sa.Column("repository", sa.String(), nullable=False),
            sa.Column("organization_id", sa.String(), nullable=False),
            sa.Column("grade", sa.String(), nullable=False),
            sa.Column("score", sa.Integer(), nullable=False),
            sa.Column("findings_count", sa.Integer(), nullable=False),
            sa.Column("commit_sha", sa.String(), nullable=False),
            sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
            sa.PrimaryKeyConstraint("repository"),
        )
        op.create_index(
            "ix_repo_security_grades_organization_id",
            "repo_security_grades",
            ["organization_id"],
        )


def downgrade() -> None:
    for tbl in (
        "repo_security_grades",
        "patch_outcome_feedback",
        "exploit_verification_outcomes",
    ):
        if _has_table(tbl):
            op.drop_table(tbl)
