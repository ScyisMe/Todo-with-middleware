from fastapi import APIRouter
from .dependancy.view import fastapi_users
from backend.config import settings

from .dependancy.auth_beckend import auth_backend
from backend.shemas.users import UserCreate, UserRead, UserUpdate

router = APIRouter(tags=["Auth"])

# Auth
router.include_router(
    fastapi_users.get_auth_router(auth_backend),
    prefix=settings.prefix.login,
)

router.include_router(
    fastapi_users.get_register_router(UserRead, UserCreate),
    prefix=settings.prefix.registration,
)

router.include_router(
    fastapi_users.get_verify_router(UserRead),
    prefix=settings.prefix.verify,
)

router.include_router(
    fastapi_users.get_reset_password_router(),
    prefix=settings.prefix.reset_password,
)

router.include_router(
    fastapi_users.get_users_router(UserRead, UserUpdate),
    prefix=settings.prefix.users,
)