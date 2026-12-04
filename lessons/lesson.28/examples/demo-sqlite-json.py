from typing import Any
from sqlalchemy import JSON, String, create_engine, select
from sqlalchemy.ext.mutable import MutableDict
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


# 1. Определение базового класса
class Base(DeclarativeBase):
    pass


# 2. Описание модели с JSON-полем
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    # MutableDict.as_mutable(JSON) позволяет отслеживать изменения внутри словаря
    settings: Mapped[dict[str, Any]] = mapped_column(
        MutableDict.as_mutable(JSON), default=dict
    )


# 3. Создание движка (в памяти для примера) и таблиц
engine = create_engine(
    "sqlite:///:memory:",
    echo=True,
)
Base.metadata.create_all(engine)

# 4. Запись, чтение и обновление данных
with Session(engine) as session:
    # Добавление записи
    user = User(
        name="Алексей",
        settings={
            "theme": "dark",
            "notifications": True,
            "tags": ["admin", "dev"],
            "no-value": None,
        },
    )
    session.add(user)
    session.commit()

    # Чтение и фильтрация по вложенному ключу JSON (требуется SQLite 3.38+)
    stmt = select(User).where(User.settings["theme"].as_string() == "dark")
    found_user = session.scalar(stmt)
    print("Найден пользователь:", found_user.name, found_user.settings)

    # Обновление ключа внутри словаря (работает благодаря MutableDict)
    found_user.settings["theme"] = "light"
    session.commit()

    # Проверка обновления
    updated_user = session.get(User, found_user.id)
    print("Обновленные настройки:", updated_user.settings)
