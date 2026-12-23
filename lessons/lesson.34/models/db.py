from sqlalchemy import (
    create_engine,
)
from sqlalchemy.orm import sessionmaker

from config import SQLA_URL, DEBUG_MODE

engine = create_engine(
    SQLA_URL,
    echo=DEBUG_MODE,  # пишем всё в консоль - только для отладки
)

session_factory = sessionmaker(bind=engine)
