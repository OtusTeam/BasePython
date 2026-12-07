from typing import TYPE_CHECKING

from sqlalchemy import (
    String,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)


from models.base import Base

if TYPE_CHECKING:
    from models.post import Post


class User(Base):

    username: Mapped[str] = mapped_column(
        String(32),
        unique=True,
    )
    email: Mapped[str | None] = mapped_column(
        String(150),
        unique=True,
    )
    full_name: Mapped[str] = mapped_column(
        String(200),
        unique=False,
        server_default="",
    )
    posts: Mapped[list["Post"]] = relationship(
        back_populates="user",
    )

    def __str__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"id={self.id},"
            f" username={self.username!r},"
            f" email={self.email!r},"
            f" full_name={self.full_name!r})"
            f")"
        )

    def __repr__(self) -> str:
        return str(self)
