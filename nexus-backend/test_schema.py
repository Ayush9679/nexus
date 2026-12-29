from pydantic import ValidationError
from app.schemas.user import UserCreate


try:
    user = UserCreate(
        firstname="   Ayush   ",
        email="Ayush@Example.com",
        password="Ayush@9679"
    )

    print("Validation successful!")
    print(user.model_dump(exclude={"password"}))

except ValidationError as e:
    print(e)