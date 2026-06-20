import pytest
import asyncio
from unittest.mock import MagicMock, AsyncMock
from src.blender_runtime.camera_manager import CameraManager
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
    return CameraManager(db_session=db_session, blender_context=mock_blender)

@pytest.mark.asyncio
async def test_create_camera(manager, db_session, mock_blender):
    async def mock_run_in_thread(func, *args, **kwargs):
        return func(*args, **kwargs)
    manager.run_in_thread = mock_run_in_thread

    result = await manager.create_camera(name="TestCamera", cam_type="PERSP", description="A test camera")
    mock_blender.execute.assert_called_once()
    
    assert result.name == "TestCamera"
    assert result.type == "PERSP"
    assert result.description == "A test camera"
