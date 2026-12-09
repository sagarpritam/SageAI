"""Add false_positive value to findingstatus enum.

Revision ID: e6f7a8b9c0d1
Revises: d5e6f7a8b9c0
Create Date: 2026-12-09 09:55:00.000000
"""

from typing import Sequence, Union

from alembic import op

revision: str = "e6f7a8b9c0d1"
down_revision: Union[str, None] = "d5e6f7a8b9c0"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    if op.get_bind().dialect.name == "postgresql":
        op.execute(
            "ALTER TYPE findingstatus ADD VALUE IF NOT EXISTS 'false_positive'"
        )


def downgrade() -> None:
    # PostgreSQL does not support removing enum values safely in-place.
    pass
