import pytest
import asyncio
from unittest.mock import MagicMock, AsyncMock
from src.blender_runtime.shader_nodes_manager import ShaderNodesManager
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
    return ShaderNodesManager(db_session=db_session, blender_context=mock_blender)

@pytest.mark.asyncio
async def test_create_shader_node(manager, db_session, mock_blender):
    async def mock_run_in_thread(func, *args, **kwargs):
        return func(*args, **kwargs)
    manager.run_in_thread = mock_run_in_thread

    result = await manager.create_shader_node(name="TestShaderNode", description="A test shader node")
    mock_blender.execute.assert_called_once()
    
    assert result.name == "TestShaderNode"
    assert result.description == "A test shader node"
