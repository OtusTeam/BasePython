from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from config import SQLA_ASYNC_URL, DEBUG_MODE

async_engine = create_async_engine(
    SQLA_ASYNC_URL,
    echo=DEBUG_MODE,  # пишем всё в консоль - только для отладки
)

async_session = async_sessionmaker(
    bind=async_engine,
    expire_on_commit=False,
)
