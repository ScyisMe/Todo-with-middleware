from fastapi_users.db import SQLAlchemyUserDatabase
from fastapi_users_db_sqlalchemy.access_token import SQLAlchemyAccessTokenDatabase
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated
from fastapi import Depends

from backend.models import db_helper, User
from ..dependancy.auth import AccessToken, OAuthAccount
from backend.utils.user_manager import UserManager


async def get_user_db(
    session: Annotated[AsyncSession, Depends(db_helper.session_dependancy)]
):
    return SQLAlchemyUserDatabase(session, User, OAuthAccount)


async def get_access_token_db(
    session: Annotated[AsyncSession, Depends(db_helper.session_dependancy)]
):
    return SQLAlchemyAccessTokenDatabase(session, AccessToken)


async def get_user_manager(
    user_db=Depends(get_user_db)
):
    yield UserManager(user_db)