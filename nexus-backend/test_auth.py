import asyncio
from uuid import uuid4

from sqlalchemy import delete

from app.models import User
from app.db.session import AsyncSessionLocal, engine
from app.services.auth import AuthService
from app.schemas.user import UserCreate, UserLogin
from app.core.security import decode_token, verify_password

from app.core.exceptions import (
    EmailAlreadyExistsError,
    InvalidCredentialsError
)


async def test_auth():

    email = f"test-{uuid4().hex}@example.com"
    password = "Nexus@12345"

    async with AsyncSessionLocal() as db:

        service = AuthService(db)

        try:

            # TEST 1: Registration

            data = UserCreate(
                firstname="Ayush",
                email=email,
                password=password
            )

            user = await service.register(data)

            assert user.id is not None
            assert user.email == email
            assert user.password_hash != password
            assert verify_password(password, user.password_hash)

            user_id = str(user.id)

            print("Registration: PASS")


            # TEST 2: Duplicate registration

            try:
                await service.register(data)

            except EmailAlreadyExistsError:
                print("Duplicate email rejection: PASS")

            else:
                raise AssertionError("Duplicate email accepted")


            # TEST 3: Valid login

            login_data = UserLogin(
                email=email,
                password=password
            )

            tokens = await service.login(login_data)

            assert tokens["access_token"]
            assert tokens["refresh_token"]
            assert tokens["token_type"] == "bearer"

            print("Valid login: PASS")


            # TEST 4: Token validation

            access = decode_token(
                tokens["access_token"]
            )

            refresh = decode_token(
                tokens["refresh_token"],
                "refresh"
            )

            assert access is not None
            assert refresh is not None

            assert access["sub"] == user_id
            assert refresh["sub"] == user_id

            print("Access token validation: PASS")
            print("Refresh token validation: PASS")


            # TEST 5: Wrong password

            try:
                await service.login(
                    UserLogin(
                        email=email,
                        password="WrongPassword"
                    )
                )

            except InvalidCredentialsError:
                print("Wrong password rejection: PASS")

            else:
                raise AssertionError("Wrong password accepted")


            # TEST 6: Nonexistent user

            try:
                await service.login(
                    UserLogin(
                        email=f"missing-{uuid4().hex}@example.com",
                        password=password
                    )
                )

            except InvalidCredentialsError:
                print("Unknown user rejection: PASS")

            else:
                raise AssertionError("Unknown user accepted")


            print("\nALL AUTH SERVICE TESTS PASSED!")


        finally:

            await db.rollback()

            await db.execute(
                delete(User).where(User.email == email)
            )

            await db.commit()

            print("Test user cleaned up.")


async def main():

    try:
        await test_auth()

    finally:
        await engine.dispose()


asyncio.run(main())