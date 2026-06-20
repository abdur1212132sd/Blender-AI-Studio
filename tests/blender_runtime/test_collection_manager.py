import pytest
import asyncio
from unittest.mock import MagicMock, AsyncMock
from src.blender_runtime.collection_manager import CollectionManager
from src.context.blender_context import BlenderContext

@pytest.fixture
def mock_blender():
    blender = MagicMock(spec=BlenderContext)
    blender.execute = AsyncMock()
    return blender

@pytest.fixture
def collection_manager(db_session, mock_blender):
    return CollectionManager(db_session=db_session, blender_context=mock_blender)

@pytest.mark.asyncio
async def test_create_collection(collection_manager, db_session, mock_blender):
    # Mocking run_in_thread
    async def mock_run_in_thread(func, *args, **kwargs):
        return func(*args, **kwargs)
    collection_manager.run_in_thread = mock_run_in_thread

    result = await collection_manager.create_collection(name="TestCollection", description="A test collection")
    mock_blender.execute.assert_called_once()
    
    assert result.name == "TestCollection"
    assert result.description == "A test collection"
