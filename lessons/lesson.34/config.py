from pathlib import Path

from sqlalchemy import URL

# BASE_DIR = Path(__file__).resolve().parent
# DB_PATH = BASE_DIR / "db.sqlite3"
# SQLA_URL = f"sqlite:///{DB_PATH}",

DEBUG_MODE = True  # только для демо и отладки!

# Postgres
# SQLA_URL = "postgresql+psycopg://postgres:password@localhost:5432/postgres"
SQLA_URL = URL.create(
    drivername="postgresql+psycopg",
    username="postgres",
    password="password",
    host="localhost",
    port=5432,
    database="postgres",
)

SQLA_ASYNC_URL = SQLA_URL.set(drivername="postgresql+asyncpg")
