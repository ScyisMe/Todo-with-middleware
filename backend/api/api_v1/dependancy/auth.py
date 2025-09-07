from fastapi_users_db_sqlalchemy.access_token import (
    SQLAlchemyBaseAccessTokenTableUUID,
)
from fastapi_users.db import SQLAlchemyBaseOAuthAccountTableUUID
from backend.models.base import Base

class AccessToken(SQLAlchemyBaseAccessTokenTableUUID, Base):
    pass

class OAuthAccount(SQLAlchemyBaseOAuthAccountTableUUID, Base):
    pass