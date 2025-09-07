from fastapi_users.authentication import AuthenticationBackend

from .strategy import get_database_strategy
from backend.core.transport import cookie_transport

auth_backend = AuthenticationBackend(
    name="cookie",
    transport=cookie_transport,
    get_strategy=get_database_strategy  # тут підключається стратегія токенів, наприклад JWTStrategy
)