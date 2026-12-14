from sqlalchemy import (
    Text,
    ForeignKey,
    CheckConstraint,
    func,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from models.base import Base
from models.posts_tags_association import PostTagAssociation

lazy from models import User, Tag


class Post(Base):

    title: Mapped[str] = mapped_column(Text)
    body: Mapped[str] = mapped_column(
        Text,
        default="",
        server_default="",
    )
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        # unique=True,  # one-to-one
        # ondelete="RESTRICT",
    )
    user: Mapped["User"] = relationship(
        back_populates="posts",
    )
    tags: Mapped[list["Tag"]] = relationship(
        secondary=PostTagAssociation.__table__,
        back_populates="posts",
    )

    __table_args__ = (
        # ограничение поля и не забываем указать имя:
        CheckConstraint(
            func.length(title) <= 100,
            name="title_length",
        ),
    )

    def __str__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"id={self.id}"
            f", title={self.title!r}"
            f", user_id={self.user_id}"
            f")"
        )

    def __repr__(self) -> str:
        return str(self)
