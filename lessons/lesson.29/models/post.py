from typing import TYPE_CHECKING

from sqlalchemy import (
    String,
    Text,
    ForeignKey,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from models.base import Base

if TYPE_CHECKING:
    from models.user import User


class Post(Base):

    title: Mapped[str] = mapped_column(String(100))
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
