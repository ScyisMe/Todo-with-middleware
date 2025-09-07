from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from backend.config import settings

class DatabaseHelper:
    def __init__(
        self,
        url: str = None,
        echo: bool = True,
        max_overflow: int = 10,
    ) -> None:
        self.engine = create_async_engine(
            url=url,
            echo=echo,
            max_overflow=max_overflow,
        )
        self.session_factory = async_sessionmaker(
            bind=self.engine,
            expire_on_commit=False,
            autocommit=False,
            autoflush=True,
        )
        
    async def session_dependancy(self):
        async with self.session_factory() as session:
            yield session
            
    async def dispose(self):
        await self.engine.dispose()
        
db_helper = DatabaseHelper(
    url=str(settings.db.url),
    echo=settings.db.echo,
    max_overflow=settings.db.max_overflow,
)

