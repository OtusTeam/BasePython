"""add tags table

Revision ID: 124b501b5d95
Revises: f839deaca816
Create Date: 2026-12-14 20:41:49.647173

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = "124b501b5d95"
down_revision: Union[str, Sequence[str], None] = "f839deaca816"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "tags",
        sa.Column(
            "name",
            postgresql.CITEXT(),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("name", name=op.f("pk_tags")),
    )


def downgrade() -> None:
    op.drop_table("tags")
