from sqlalchemy import (
    Text,
    ForeignKey,
    CheckConstraint,
    func,
)
from sqlalchemy.dialects.postgresql import CITEXT
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from models.base import BaseModel
from models.posts_tags_association import PostTagAssociation
from models.mixins import CreatedAt

lazy from models import Post


class Tag(CreatedAt, BaseModel):

    name: Mapped[str] = mapped_column(
        CITEXT,
        primary_key=True,
    )

    posts: Mapped[list["Post"]] = relationship(
        secondary=PostTagAssociation.__table__,
        back_populates="tags",
    )

    def __str__(self) -> str:
        return f"{self.__class__.__name__}(name={self.name!r})"

    def __repr__(self) -> str:
        return str(self)
