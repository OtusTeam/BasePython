from sqlalchemy import (
    CheckConstraint,
    func,
    Text,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)


from models.base import Base

lazy from models.post import Post


class User(Base):

    username: Mapped[str] = mapped_column(
        Text,
        unique=True,
    )
    full_name: Mapped[str] = mapped_column(
        Text,
        unique=False,
        server_default="",
    )
    email: Mapped[str | None] = mapped_column(
        Text,
        unique=True,
    )
    posts: Mapped[list["Post"]] = relationship(
        back_populates="user",
    )

    __table_args__ = (
        # ограничение поля и не забываем указать имя:
        CheckConstraint(
            func.length(username) <= 32,
            name="username_length",
        ),
        CheckConstraint(
            func.length(full_name) <= 200,
            name="full_name_length",
        ),
        CheckConstraint(
            func.length(email) <= 150,
            name="email_length",
        ),
    )

    def __str__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"id={self.id},"
            f" username={self.username!r},"
            # f" email={self.email!r},"
            f" full_name={self.full_name!r})"
            f")"
        )

    def __repr__(self) -> str:
        return str(self)
