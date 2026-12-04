from sqlalchemy import (
    create_engine,
    select,
    String,
    or_,
)
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    Session,
)

DEBUG_MODE = True  # только для демо и отладки!

engine = create_engine(
    "sqlite:///./blog.db",
    echo=DEBUG_MODE,  # пишем всё в консоль - только для отладки
)


class Base(DeclarativeBase):
    pass


class User(Base):

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        primary_key=True,
    )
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


# я скопировал это из отладочной консоли
# просто для демонстрации.
# в реально проекте это делать НЕ НАДО.
got_this_SQL = """
CREATE TABLE users (
	id INTEGER NOT NULL, 
	username VARCHAR(32) NOT NULL, 
	email VARCHAR(150), 
	full_name VARCHAR(200) DEFAULT '' NOT NULL, 
	PRIMARY KEY (id), 
	UNIQUE (username), 
	UNIQUE (email)
);
"""


def create_tables():
    print([User.__table__])
    print(Base.metadata.tables)
    Base.metadata.create_all(bind=engine)


def insert_values(session: Session):
    bob = User(
        username="Bob",
        email=None,
        full_name="Bob White",
    )
    alice = User(
        username="Alice",
        email="alice@example.com",
        full_name="Alice Black",
    )
    john = User(
        username="John",
    )
    print(bob)
    print(alice)
    print(john)

    session.add(john)
    session.add_all([alice, bob])

    session.commit()


def fetch_values(session: Session):
    statement = select(User).order_by(User.id)
    # users = session.execute(statement).scalars().all()
    users = session.scalars(statement).all()
    for user in users:
        print(user)

    statement = select(User).where(
        # User.email.is_not(None),
        User.email.is_(None),
        or_(
            User.full_name.ilike("%john%"),
            User.username.ilike("%john%"),
        ),
    )
    user = session.scalar(statement)
    if user is None:
        print("no user found")
        return
    print(user)
    print("id:", user.id)
    print("username:", user.username)
    print("email:", user.email)
    print("full_name:", user.full_name)


def main():
    # create_tables()
    with Session(engine) as session:
        # insert_values(session)
        fetch_values(session)


if __name__ == "__main__":
    main()
