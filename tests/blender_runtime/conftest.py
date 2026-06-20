import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.db.session import Base
import src.db.models  # Import models to register them with Base.metadata
from src.context.blender_context import BlenderContext
from unittest.mock import AsyncMock, MagicMock

from sqlalchemy.pool import StaticPool

@pytest.fixture(scope="session")
def engine():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )
    Base.metadata.create_all(bind=engine)
    return engine

@pytest.fixture
def db_session(engine):
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = SessionLocal()
    # Ensure tables are clean
    for table in reversed(Base.metadata.sorted_tables):
        session.execute(table.delete())
    session.commit()
    try:
        yield session
    finally:
        session.close()

@pytest.fixture
def mock_blender():
    blender = MagicMock(spec=BlenderContext)
    blender.execute = AsyncMock(return_value={"status": "success", "result": None})
    return blender
