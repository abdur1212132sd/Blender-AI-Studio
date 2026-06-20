import pytest
import asyncio
from unittest.mock import MagicMock, AsyncMock
from src.blender_runtime.animation_manager import AnimationManager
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
    return AnimationManager(db_session=db_session, blender_context=mock_blender)

@pytest.mark.asyncio
async def test_create_animation(manager, db_session, mock_blender):
    async def mock_run_in_thread(func, *args, **kwargs):
        return func(*args, **kwargs)
    manager.run_in_thread = mock_run_in_thread

    result = await manager.create_animation(name="TestAnim", frames=100, description="A test animation")
    mock_blender.execute.assert_called_once()
    
    assert result.name == "TestAnim"
    assert result.frames == 100
    assert result.description == "A test animation"
