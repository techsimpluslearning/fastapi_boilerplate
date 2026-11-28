

from collections.abc import AsyncIterator
from sqlalchemy.ext.asyncio import AsyncAttrs, AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase
from core.config import get_settings

setting = get_settings()

class Base(AsyncAttrs, DeclarativeBase):
    "Every model (table) inherits from the base"
    pass


engine = create_async_engine(url=setting.DATABASE_URL, echo=True,)
SessionLocal = async_sessionmaker(bind=engine, expire_on_commit=False)


async def get_db() -> AsyncIterator[AsyncSession]:
    async with SessionLocal() as session:
        yield session

        


