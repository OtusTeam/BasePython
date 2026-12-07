from sqlalchemy import (
    create_engine,
    select,
    Table,
    MetaData,
    Column,
    Integer,
    String,
    insert,
)
from sqlalchemy.dialects import sqlite

DEBUG_MODE = True  # только для демо и отладки!

engine = create_engine(
    "sqlite:///./blog.db",
    echo=DEBUG_MODE,  # пишем всё в консоль - только для отладки
)

metadata = MetaData()

users_table = Table(
    "users",
    metadata,
    Column(
        "id",
        Integer,
        primary_key=True,
        nullable=False,
    ),
    Column(
        "username",
        String(32),
        unique=True,
        nullable=False,
    ),
    Column(
        "email",
        String(150),
        unique=True,
        nullable=True,
    ),
    Column(
        "full_name",
        String(200),
        unique=False,
        nullable=False,
        server_default="",
    ),
)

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
    print([users_table])
    print(metadata.tables)
    metadata.create_all(bind=engine)


def insert_values():
    statement = insert(users_table).values(
        [
            {
                users_table.c.username: "john",
                users_table.c.email: "john@example.com",
                users_table.c.full_name: "John Smith",
            },
            {
                users_table.c.username: "Bob",
                users_table.c.email: None,
                users_table.c.full_name: "Bob White",
            },
        ]
    )
    print("statement:")
    print(statement)
    compiled = statement.compile(
        dialect=sqlite.dialect(),
        compile_kwargs={"literal_binds": True},
    )
    print("compiled:")
    print(compiled)

    with engine.connect() as conn:
        conn.execute(statement)

        conn.commit()


def fetch_values():
    statement = select(users_table).where(
        users_table.c.email.is_not(None),
        users_table.c.full_name.ilike("%john%"),
    )
    print("statement:")
    # print(statement)

    with engine.connect() as conn:
        res = conn.execute(statement)
        for row in res.all():
            print(row)
            print("id:", row.id)
            print("username:", row.username)
            print("email:", row.email)
            print("full_name:", row.full_name)


def main():
    # create_tables()
    # insert_values()
    fetch_values()


if __name__ == "__main__":
    main()
