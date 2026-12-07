from sqlalchemy import (
    create_engine,
    event,
)
from sqlalchemy.orm import sessionmaker

from config import DB_PATH, DEBUG_MODE

engine = create_engine(
    f"sqlite:///{DB_PATH}",
    echo=DEBUG_MODE,  # пишем всё в консоль - только для отладки
    connect_args={"timeout": 5},  # ожидание разблокировки БД в секундах
)

Session = sessionmaker(bind=engine)


#


@event.listens_for(engine, "connect")
def set_sqlite_pragma(dbapi_connection, connection_record):
    if engine.dialect.name != "sqlite":
        return
    cursor = dbapi_connection.cursor()
    # 1. Включение внешних ключей
    cursor.execute("PRAGMA foreign_keys = ON;")
    # 2. WAL-режим: чтение не блокирует запись, значительно выше скорость
    cursor.execute("PRAGMA journal_mode = WAL;")
    # 3. Оптимальный баланс скорости и надёжности для WAL
    cursor.execute("PRAGMA synchronous = NORMAL;")
    # 4. Таймаут ожидания при блокировках (в миллисекундах)
    cursor.execute("PRAGMA busy_timeout = 3000;")
    # 5. Хранение временных таблиц и индексов в оперативной памяти
    cursor.execute("PRAGMA temp_store = MEMORY;")
    # 6. Кэш страниц в памяти (отрицательное число = килобайты, здесь ~64 МБ)
    cursor.execute("PRAGMA cache_size = -64000;")
    cursor.close()
