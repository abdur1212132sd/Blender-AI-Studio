import pytest
import asyncio
from unittest.mock import MagicMock, AsyncMock
from src.blender_runtime.scene_manager import SceneManager
from src.context.blender_context import BlenderContext

@pytest.fixture
def mock_blender():
    blender = MagicMock(spec=BlenderContext)
    blender.execute = AsyncMock()
    return blender

@pytest.fixture
def scene_manager(db_session, mock_blender):
    return SceneManager(db_session=db_session, blender_context=mock_blender)

@pytest.mark.asyncio
async def test_create_scene(scene_manager, db_session, mock_blender):
    # Mocking the run_in_thread to just call the function directly for testing
    async def mock_run_in_thread(func, *args, **kwargs):
        return func(*args, **kwargs)
    scene_manager.run_in_thread = mock_run_in_thread

    # Execute
    result = await scene_manager.create_scene(name="TestScene", description="A test scene")
    
    # Assert DB and Blender were called
    mock_blender.execute.assert_called_once()
    
    assert result.name == "TestScene"
    assert result.description == "A test scene"
