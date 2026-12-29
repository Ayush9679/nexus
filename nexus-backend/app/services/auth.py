from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from starlette.concurrency import run_in_threadpool
from app.api.dependencies import get_current_user
from app.models import User

from app.models import User
from app.schemas.user import UserCreate, UserLogin
from app.repositories.user import UserRepository

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token
)

from app.core.exceptions import (
    EmailAlreadyExistsError,
    InvalidCredentialsError,
    InactiveUserError
)


class AuthService:

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repository = UserRepository(db)

    async def register(self, data: UserCreate) -> User:

        existing_user = await self.repository.get_by_email(
            data.email
        )

        if existing_user is not None:
            raise EmailAlreadyExistsError(
                "Email already registered"
            )

        hashed_password = await run_in_threadpool(
            hash_password,
            data.password
        )

        try:
            user = await self.repository.create(
                firstname=data.firstname,
                email=data.email,
                password_hash=hashed_password
            )

            await self.db.commit()

            return user

        except IntegrityError as exc:
            await self.db.rollback()

            sqlstate = getattr(exc.orig, "sqlstate", None)

            if sqlstate == "23505":
                existing = await self.repository.get_by_email(
                    data.email
                )

                if existing is not None:
                    raise EmailAlreadyExistsError(
                        "Email already registered"
                    ) from exc

            raise

        except Exception:
            await self.db.rollback()
            raise

    async def login(self, data: UserLogin) -> dict:

        user = await self.repository.get_by_email(
            data.email
        )

        if user is None:
            raise InvalidCredentialsError(
                "Invalid email or password"
            )

        password_valid = await run_in_threadpool(
            verify_password,
            data.password,
            user.password_hash
        )

        if not password_valid:
            raise InvalidCredentialsError(
                "Invalid email or password"
            )

        if not user.is_active:
            raise InactiveUserError(
                "User account is inactive"
            )

        access_token = create_access_token(str(user.id))

        refresh_token = create_refresh_token(str(user.id))

        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer"
        }
