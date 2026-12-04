from sqlalchemy import (
    create_engine,
    text,
    select,
)

DEBUG_MODE = True  # только для демо и отладки!

engine = create_engine(
    "sqlite:///:memory:",
    echo=DEBUG_MODE,  # пишем всё в консоль - только для отладки
)


with engine.connect() as conn:
    res = conn.execute(text("select 1 + 2, 3 + 4;"))
    print(res.fetchall())

    res = conn.execute(
        select(
            text("1"),
            text("'2'"),
        )
    )
    print(res.fetchall())

    name = "Bob"
    res = conn.execute(
        select(text(":name")),
        {"name": name},
    )
    print(res.fetchall())
