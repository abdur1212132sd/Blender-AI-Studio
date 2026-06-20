import pytest
import asyncio
from unittest.mock import MagicMock, AsyncMock
from src.blender_runtime.light_manager import LightManager
from src.context.blender_context import BlenderContext

@pytest.fixture
def db_session():
    return MagicMock()

@pytest.fixture
def mock_blender():
    blender = MagicMock(spec=BlenderContext)
    blender.execute = AsyncMock()
    return blender

@pytest.fixture
def manager(db_session, mock_blender):
    return LightManager(db_session=db_session, blender_context=mock_blender)

@pytest.mark.asyncio
async def test_create_light(manager, db_session, mock_blender):
    async def mock_run_in_thread(func, *args, **kwargs):
        return func(*args, **kwargs)
    manager.run_in_thread = mock_run_in_thread

    result = await manager.create_light(name="TestLight", light_type="POINT", description="A test light")
    mock_blender.execute.assert_called_once()
    
    assert result.name == "TestLight"
    assert result.type == "POINT"
    assert result.description == "A test light"
