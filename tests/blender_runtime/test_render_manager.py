import pytest
import asyncio
from unittest.mock import MagicMock, AsyncMock
from src.blender_runtime.render_manager import RenderManager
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
    return RenderManager(db_session=db_session, blender_context=mock_blender)

@pytest.mark.asyncio
async def test_create_setting(manager, db_session, mock_blender):
    async def mock_run_in_thread(func, *args, **kwargs):
        return func(*args, **kwargs)
    manager.run_in_thread = mock_run_in_thread

    result = await manager.create_setting(name="TestRender", res_x=1280, res_y=720, engine="EEVEE")
    mock_blender.execute.assert_called_once()
    
    assert result.name == "TestRender"
    assert result.engine == "EEVEE"
    assert result.resolution_x == 1280
