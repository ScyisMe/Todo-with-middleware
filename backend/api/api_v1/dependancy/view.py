import uuid
from fastapi_users import FastAPIUsers

from backend.models.users import User
from .auth_beckend import auth_backend
from ..actions.crud import get_user_manager

fastapi_users = FastAPIUsers[User, uuid.UUID](
    get_user_manager,
    [auth_backend],
)