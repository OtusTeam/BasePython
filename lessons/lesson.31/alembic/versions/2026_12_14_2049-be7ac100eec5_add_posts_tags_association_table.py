"""add posts-tags association table

Revision ID: be7ac100eec5
Revises: 124b501b5d95
Create Date: 2026-12-14 20:49:24.542173

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = "be7ac100eec5"
down_revision: Union[str, Sequence[str], None] = "124b501b5d95"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "posts_tags_association",
        sa.Column(
            "post_id",
            sa.BigInteger(),
            nullable=False,
        ),
        sa.Column(
            "tag_name",
            postgresql.CITEXT(),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["post_id"],
            ["posts.id"],
            name=op.f("fk_posts_tags_association_post_id_posts"),
        ),
        sa.ForeignKeyConstraint(
            ["tag_name"],
            ["tags.name"],
            name=op.f("fk_posts_tags_association_tag_name_tags"),
        ),
        sa.PrimaryKeyConstraint(
            "post_id",
            "tag_name",
            name=op.f("pk_posts_tags_association"),
        ),
    )


def downgrade() -> None:
    op.drop_table("posts_tags_association")
