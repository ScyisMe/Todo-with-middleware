from fastapi_users.db import SQLAlchemyBaseOAuthAccountTableUUID
from .base import Base

class OAuthAccount(SQLAlchemyBaseOAuthAccountTableUUID, Base):
    pass