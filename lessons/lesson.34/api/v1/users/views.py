from fastapi import APIRouter, status

from models.user import User
from schemas.user import UserCreate, UserRead
from api.v1.users.dependencies import GetUser, GetCrud

router = APIRouter(
    prefix="/users",
    tags=["users"],
)


@router.get(
    "/",
    response_model=list[UserRead],
)
def get_users(
    crud: GetCrud,
) -> list[User]:
    return crud.get_users()


@router.post(
    "/",
    response_model=UserRead,
    status_code=status.HTTP_201_CREATED,
)
def create_user(
    crud: GetCrud,
    user_create: UserCreate,
) -> User:
    return crud.create_user(user_create)


@router.get(
    "/{user_id}/",
    response_model=UserRead,
    responses={
        status.HTTP_404_NOT_FOUND: {
            "description": "User not found",
            "content": {
                "application/json": {
                    "example": {
                        "detail": "User #0 not found",
                    },
                }
            },
        },
    },
)
def get_user(
    user: GetUser,
) -> User:
    return user
