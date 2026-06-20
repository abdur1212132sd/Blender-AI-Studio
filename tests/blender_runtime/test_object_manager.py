import pytest
import asyncio
from unittest.mock import MagicMock, AsyncMock
from src.blender_runtime.object_manager import ObjectManager
from src.context.blender_context import BlenderContext

@pytest.fixture
def mock_blender():
    blender = MagicMock(spec=BlenderContext)
    blender.execute = AsyncMock()
    return blender

@pytest.fixture
def object_manager(db_session, mock_blender):
    return ObjectManager(db_session=db_session, blender_context=mock_blender)

@pytest.mark.asyncio
async def test_create_object(object_manager, db_session, mock_blender):
    # Mocking run_in_thread
    async def mock_run_in_thread(func, *args, **kwargs):
        return func(*args, **kwargs)
    object_manager.run_in_thread = mock_run_in_thread

    result = await object_manager.create_object(name="TestObject", obj_type="MESH", description="A test object")
    mock_blender.execute.assert_called_once()
    
    assert result.name == "TestObject"
    assert result.type == "MESH"
    assert result.description == "A test object"
