from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import User

class UserRepository:

    def __init__(self, db: AsyncSession):
        self.db = db
    async def get_by_email(self, email: str) -> User | None:

        statement = select(User).where(
        User.email == email.lower()
        )

        result = await self.db.execute(statement)

        return result.scalar_one_or_none()
    async def get_by_id(self, user_id: UUID) -> User | None:

        statement = select(User).where(
            User.id == user_id
        )

        result = await self.db.execute(statement)

        return result.scalar_one_or_none()
    async def create(
    self,
    firstname: str,
    email: str,
    password_hash: str
    ) -> User:

        user = User(
            firstname=firstname,
            email=email.lower(),
            password_hash=password_hash
        )

        self.db.add(user)

        await self.db.flush()

        await self.db.refresh(user)

        return user

    async def exists_by_email(self, email: str) -> bool:

        user = await self.get_by_email(email)

        return user is not None