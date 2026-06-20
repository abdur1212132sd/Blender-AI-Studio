import logging
from typing import List, Optional
from sqlalchemy.orm import Session
from src.db.models import ShaderNode
from src.context.blender_context import BlenderContext
from .base_manager import BaseManager

logger = logging.getLogger(__name__)

class ShaderNodesManager(BaseManager):
    """Manage Blender Shader Nodes using BlenderContext and SQLAlchemy DB."""

    def __init__(self, db_session: Session, blender_context: BlenderContext):
        super().__init__(db_session, blender_context)

    async def list_shader_nodes(self) -> List[ShaderNode]:
        """Return a list of all shader nodes from DB."""
        logger.info({"manager": "ShaderNodesManager", "operation": "list_shader_nodes", "msg": "Listing shader nodes"})
        def _list():
            return self.db.query(ShaderNode).all()
        return await self.run_in_thread(_list)

    async def get_shader_node(self, node_id: int) -> Optional[ShaderNode]:
        """Retrieve a single shader node by ID."""
        logger.info({"manager": "ShaderNodesManager", "operation": "get_shader_node", "node_id": node_id})
        def _get():
            return self.db.query(ShaderNode).filter(ShaderNode.id == node_id).first()
        return await self.run_in_thread(_get)

    async def create_shader_node(self, name: str, description: Optional[str] = None) -> ShaderNode:
        """Create a new shader node group in DB and Blender."""
        logger.info({"manager": "ShaderNodesManager", "operation": "create_shader_node", "name": name})
        
        # Create in DB
        def _create_db():
            new_node = ShaderNode(name=name, description=description)
            self.db.add(new_node)
            self.db.commit()
            self.db.refresh(new_node)
            return new_node
            
        new_node = await self.run_in_thread(_create_db)
        
        # Create in Blender using BlenderContext
        code = f"""import bpy
new_node_group = bpy.data.node_groups.new(name='{name}', type='ShaderNodeTree')
"""
        await self.blender.execute(code)
        
        return new_node

    async def update_shader_node(self, shader_node_id: int, **kwargs) -> Optional[ShaderNode]:
        logger.info({"manager": "ShaderNodesManager", "operation": "update_shader_node", "shader_node_id": shader_node_id})
        obj = await self.get_shader_node(shader_node_id)
        if not obj:
            return None

        def _update_db():
            for key, value in kwargs.items():
                if value is not None and hasattr(obj, key):
                    setattr(obj, key, value)
            self.db.commit()
            self.db.refresh(obj)
            return obj

        return await self.run_in_thread(_update_db)

    async def delete_shader_node(self, node_id: int) -> bool:
        """Delete a shader node by ID from DB and Blender."""
        logger.info({"manager": "ShaderNodesManager", "operation": "delete_shader_node", "node_id": node_id})
        node = await self.get_shader_node(node_id)
        if not node:
            return False

        node_name = node.name

        def _delete_db():
            self.db.delete(node)
            self.db.commit()

        await self.run_in_thread(_delete_db)
        
        # Delete in Blender using BlenderContext
        code = f"""import bpy
ng = bpy.data.node_groups.get('{node_name}')
if ng:
    bpy.data.node_groups.remove(ng)
"""
        await self.blender.execute(code)
        return True
