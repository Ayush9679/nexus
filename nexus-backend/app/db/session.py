from collections.abc import AsyncGenerator
from sqlalchemy.ext.asyncio import(
    create_async_engine,
    AsyncSession,
    async_sessionmaker
)
from app.core.config import settings

engine=create_async_engine(settings.DATABASE_URL,echo=settings.DEBUG,pool_size=10,pool_timeout=30,pool_recycle=1800,pool_pre_ping=True,max_overflow=20)

AsyncSessionLocal=async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    autoflush=False,
    expire_on_commit=False
)
async def get_db()->AsyncGenerator[AsyncSession,None]:
    async with AsyncSessionLocal() as session:
        try:
            yield session 
        except Exception:
            await session.rollback()
            raise