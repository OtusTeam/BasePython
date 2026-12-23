from typing import Annotated

from fastapi import Depends, HTTPException, status
from sqlalchemy.testing.pickleable import User

from api.v1.dependencies.session import GetSession
from api.v1.users.crud import Crud


def get_crud(
    session: GetSession,
) -> Crud:
    return Crud(session=session)


GetCrud = Annotated[
    Crud,
    Depends(get_crud),
]


def get_user(
    crud: GetCrud,
    user_id: int,
) -> User:
    user = crud.get_user(user_id)
    if user is not None:
        return user

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"User #{user_id} not found",
    )


GetUser = Annotated[
    User,
    Depends(get_user),
]
