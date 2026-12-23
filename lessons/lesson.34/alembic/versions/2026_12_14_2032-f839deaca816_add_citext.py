"""add CITEXT

Revision ID: f839deaca816
Revises: 198e5b726f33
Create Date: 2026-12-14 20:32:03.978728

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = "f839deaca816"
down_revision: Union[str, Sequence[str], None] = "198e5b726f33"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("create extension if not exists CITEXT;")


def downgrade() -> None:
    op.execute("drop extension if exists CITEXT;")
