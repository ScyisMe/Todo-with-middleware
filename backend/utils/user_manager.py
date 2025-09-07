import uuid
import logging
from typing import Optional

from fastapi import Depends, Request
from fastapi_users import BaseUserManager, UUIDIDMixin

from backend.models import User
from backend.config import settings

log = logging.getLogger(__name__).info


class UserManager(UUIDIDMixin, BaseUserManager[User, uuid.UUID]):
    reset_password_token_secret = settings.auth.private_key
    verification_token_secret = settings.auth.private_key

    async def on_after_register(self, user: User, request: Optional[Request] = None):
        log("User %s has registered.", user.id)

    async def on_after_forgot_password(
        self, user: User, token: str, request: Optional[Request] = None
    ):
        log("User %s has forgot their password. Reset token: %s", user.id, token)

    async def on_after_request_verify(
        self, user: User, token: str, request: Optional[Request] = None
    ):
        log("Verification requested for user %s. Verification token: %s", user.id, token)