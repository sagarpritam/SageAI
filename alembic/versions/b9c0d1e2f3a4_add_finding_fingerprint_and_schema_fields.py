"""Add standardized finding schema_version, fingerprint, and provenance columns.

Revision ID: b9c0d1e2f3a4
Revises: a8b9c0d1e2f3
Create Date: 2026-12-11 09:50:00.000000
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "b9c0d1e2f3a4"
down_revision: Union[str, None] = "a8b9c0d1e2f3"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "findings", sa.Column("fingerprint", sa.String(length=64), nullable=True)
    )
    op.add_column(
        "findings", sa.Column("schema_version", sa.String(length=16), nullable=True)
    )
    op.add_column("findings", sa.Column("source", sa.String(length=128), nullable=True))
    op.add_column(
        "findings", sa.Column("evidence_type", sa.String(length=64), nullable=True)
    )
    op.add_column(
        "findings", sa.Column("confidence", sa.String(length=32), nullable=True)
    )
    op.create_index(
        "ix_findings_fingerprint", "findings", ["fingerprint"], unique=False
    )


def downgrade() -> None:
    op.drop_index("ix_findings_fingerprint", table_name="findings")
    op.drop_column("findings", "confidence")
    op.drop_column("findings", "evidence_type")
    op.drop_column("findings", "source")
    op.drop_column("findings", "schema_version")
    op.drop_column("findings", "fingerprint")
