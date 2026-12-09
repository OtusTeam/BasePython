"""add email to users table

Revision ID: 198e5b726f33
Revises: 5538932a39bc
Create Date: 2026-12-09 21:17:21.637170

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = "198e5b726f33"
down_revision: Union[str, Sequence[str], None] = "5538932a39bc"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "users",
        sa.Column("email", sa.Text(), nullable=True),
    )
    op.create_unique_constraint(op.f("uq_users_email"), "users", ["email"])


def downgrade() -> None:
    op.drop_constraint(op.f("uq_users_email"), "users", type_="unique")
    op.drop_column("users", "email")
