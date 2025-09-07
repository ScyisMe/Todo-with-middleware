from fastapi_users.db import SQLAlchemyBaseUserTableUUID
from typing import List
from sqlalchemy.orm import relationship, Mapped

from typing import TYPE_CHECKING
from .base import Base

if TYPE_CHECKING:
    from backend.api.api_v1.dependancy.auth import OAuthAccount


class User(SQLAlchemyBaseUserTableUUID, Base):
    oauth_accounts: Mapped[List["OAuthAccount"]] = relationship(
        "OAuthAccount", lazy="joined"
    )
