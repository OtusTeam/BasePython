__all__ = ("Base",)

from sqlalchemy.orm import (
    DeclarativeBase,
    declared_attr,
)

from models.mixins import IdIntPK


class BaseModel(DeclarativeBase):

    @declared_attr.directive
    @classmethod
    def __tablename__(cls) -> str:
        return f"{cls.__name__.lower()}s"


class Base(IdIntPK, BaseModel):
    __abstract__ = True
