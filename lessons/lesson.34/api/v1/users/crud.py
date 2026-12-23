"""
Стандартные действия:

Create
Read
Update
Delete
"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from models import User
lazy from schemas.user import UserCreate

class Crud:
    def __init__(self, session: Session) -> None:
        self.session = session

    def get_users(self) -> list[User]:
        statement = select(User).order_by(User.id)
        users = self.session.scalars(statement)
        return list(users.all())

    def get_user(self, user_id: int) -> User | None:
        return self.session.get(User, user_id)

    def create_user(self, user_create: "UserCreate") -> User:
        user = User(**user_create.model_dump())
        self.session.add(user)
        self.session.commit()
        # self.session.refresh(user)
        return user
