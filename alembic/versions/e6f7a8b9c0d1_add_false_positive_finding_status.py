"""Add false_positive value to findingstatus enum.

Revision ID: e6f7a8b9c0d1
Revises: d5e6f7a8b9c0
Create Date: 2026-12-09 09:55:00.000000
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "e6f7a8b9c0d1"
down_revision: Union[str, None] = "d5e6f7a8b9c0"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

_OLD_ENUM = sa.Enum(
    "new",
    "confirmed",
    "in_progress",
    "fixed",
    "accepted_risk",
    "reopened",
    name="findingstatus",
)
_NEW_ENUM = sa.Enum(
    "new",
    "confirmed",
    "in_progress",
    "fixed",
    "accepted_risk",
    "false_positive",
    "reopened",
    name="findingstatus",
)


def upgrade() -> None:
    dialect = op.get_bind().dialect.name
    if dialect == "postgresql":
        op.execute(
            "ALTER TYPE findingstatus ADD VALUE IF NOT EXISTS 'false_positive'"
        )
    else:
        with op.batch_alter_table("findings") as batch_op:
            batch_op.alter_column(
                "status",
                existing_type=_OLD_ENUM,
                type_=_NEW_ENUM,
                existing_nullable=False,
            )


def downgrade() -> None:
    dialect = op.get_bind().dialect.name
    if dialect != "postgresql":
        with op.batch_alter_table("findings") as batch_op:
            batch_op.alter_column(
                "status",
                existing_type=_NEW_ENUM,
                type_=_OLD_ENUM,
                existing_nullable=False,
            )
