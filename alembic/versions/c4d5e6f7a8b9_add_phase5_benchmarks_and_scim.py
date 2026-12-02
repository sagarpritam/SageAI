"""Add Phase 5 benchmark runs and SCIM identity tables.

Revision ID: c4d5e6f7a8b9
Revises: b3c4d5e6f7a8
Create Date: 2026-12-02 12:30:00.000000
"""

from typing import Sequence, Union

import sqlalchemy as sa

from alembic import op

revision: str = "c4d5e6f7a8b9"
down_revision: Union[str, None] = "b3c4d5e6f7a8"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def _has_table(name: str) -> bool:
    return sa.inspect(op.get_bind()).has_table(name)


def upgrade() -> None:
    if not _has_table("benchmark_runs"):
        op.create_table(
            "benchmark_runs",
            sa.Column("id", sa.String(), nullable=False),
            sa.Column("suite_name", sa.String(), nullable=False),
            sa.Column("total_cases", sa.Integer(), nullable=False),
            sa.Column("true_positives", sa.Integer(), nullable=False),
            sa.Column("false_positives", sa.Integer(), nullable=False),
            sa.Column("false_negatives", sa.Integer(), nullable=False),
            sa.Column("precision", sa.Float(), nullable=False),
            sa.Column("recall", sa.Float(), nullable=False),
            sa.Column("f1_score", sa.Float(), nullable=False),
            sa.Column("mttr_seconds", sa.Float(), nullable=False),
            sa.Column("patch_compile_pass_rate", sa.Float(), nullable=False),
            sa.Column("details_json", sa.Text(), nullable=False),
            sa.Column("executed_at", sa.DateTime(timezone=True), nullable=False),
            sa.PrimaryKeyConstraint("id"),
        )
        op.create_index(
            "ix_benchmark_runs_suite_name",
            "benchmark_runs",
            ["suite_name"],
        )
        op.create_index(
            "ix_benchmark_runs_executed_at",
            "benchmark_runs",
            ["executed_at"],
        )

    if not _has_table("scim_identities"):
        op.create_table(
            "scim_identities",
            sa.Column("id", sa.String(), nullable=False),
            sa.Column("organization_id", sa.String(), sa.ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False),
            sa.Column("user_id", sa.String(), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
            sa.Column("external_id", sa.String(), nullable=False),
            sa.Column("user_name", sa.String(), nullable=False),
            sa.Column("display_name", sa.String(), nullable=True),
            sa.Column("active", sa.Boolean(), nullable=False),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
            sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
            sa.PrimaryKeyConstraint("id"),
        )
        op.create_index(
            "ix_scim_identities_organization_id",
            "scim_identities",
            ["organization_id"],
        )
        op.create_index(
            "ix_scim_identities_user_id",
            "scim_identities",
            ["user_id"],
            unique=True,
        )
        op.create_index(
            "ix_scim_identities_external_id",
            "scim_identities",
            ["external_id"],
        )
        op.create_index(
            "ix_scim_identities_user_name",
            "scim_identities",
            ["user_name"],
        )


def downgrade() -> None:
    for tbl in ("scim_identities", "benchmark_runs"):
        if _has_table(tbl):
            op.drop_table(tbl)
