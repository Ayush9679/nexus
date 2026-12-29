import asyncio

from sqlalchemy import text
from app.db.session import engine


async def test_connection():
    try:
        async with engine.connect() as connection:
            result = await connection.execute(
                text("SELECT 1")
            )

            print("Database response:", result.scalar())
            print("PostgreSQL connected successfully!")

    finally:
        await engine.dispose()


asyncio.run(test_connection())