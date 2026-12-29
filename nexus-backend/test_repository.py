import asyncio
from uuid import uuid4

from app.db.session import AsyncSessionLocal, engine
from app.repositories.user import UserRepository
from app.core.security import hash_password


async def test_repository():

    async with AsyncSessionLocal() as db:

        repository = UserRepository(db)

        email = f"test-{uuid4().hex}@example.com"

        try:
            user = await repository.create(
                firstname="Ayush",
                email=email,
                password_hash=hash_password("Nexus@12345")
            )

            print("User created:", user.id)

            found_user = await repository.get_by_email(email)
            assert found_user is not None
            assert found_user.id == user.id

            print("Found by email:", found_user.firstname)

            found_by_id = await repository.get_by_id(user.id)
            assert found_by_id is not None
            assert found_by_id.id == user.id

            print("Found by ID:", found_by_id.id)

            exists = await repository.exists_by_email(email)
            assert exists is True

            print("Email exists:", exists)

            missing = await repository.get_by_email(
                f"missing-{uuid4().hex}@example.com"
            )
            assert missing is None

            print("Missing user:", missing)

            print("Repository test successful!")

        finally:
            await db.rollback()
            print("Test transaction rolled back.")


async def main():
    try:
        await test_repository()
    finally:
        await engine.dispose()


asyncio.run(main())